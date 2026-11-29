"""Vom Nutzer physisch gehaltene Modifier während gesendeter Eingaben neutralisieren.

Problem: Der Hook kann nur die *Haupttaste* eines Triggers unterdrücken. Strg/Alt/Shift/Win
sind beim Spiel bereits angekommen, bevor feststeht, dass es ein Hotkey wird. Hält der Nutzer
z. B. bei Trigger ``ctrl+f1`` Strg noch gedrückt, würde ein getipptes ``w`` als Strg+W
(Fenster schließen) ankommen.

Lösung (wie ``Send`` in AutoHotkey): Vor dem Senden werden die gehaltenen Modifier per
Software losgelassen und danach – falls der Nutzer sie noch hält – wieder gedrückt. Bei Alt
und Win wird ein wirkungsloser Masken-Tastendruck eingefügt, damit das Loslassen nicht das
Fenster- bzw. Startmenü öffnet.
"""

from __future__ import annotations

import logging
import threading

from inputforge.core.keys import MODIFIER_OF
from inputforge.platform.base import InputBackend

log = logging.getLogger(__name__)

_MENU_MODIFIERS = frozenset({"alt", "win"})


def needs_mask(keys: list[str]) -> bool:
    """``True``, wenn unter ``keys`` Alt oder Win ist (Loslassen könnte ein Menü öffnen)."""
    return any(MODIFIER_OF.get(k) in _MENU_MODIFIERS for k in keys)


class PhysicalModifiers:
    """Modifier-Zustand aus Sicht des Hooks (nur echte Eingaben, keine eigenen)."""

    def __init__(self, backend: InputBackend) -> None:
        self._backend = backend
        self._held: frozenset[str] = frozenset()
        self._lock = threading.Lock()
        self._restored: set[str] = set()

    def held(self) -> frozenset[str]:
        """Aktuell physisch gehaltene Modifier (seitenspezifische Namen, z. B. ``lctrl``)."""
        return self._held

    def on_input(self, key: str, down: bool) -> None:
        """Vom Hook-Thread aufgerufen – muss sofort zurückkehren."""
        if key not in MODIFIER_OF:
            return
        if down:
            self._held = self._held | {key}
            return
        self._held = self._held - {key}
        with self._lock:
            restored = key in self._restored
            self._restored.discard(key)
        if restored:
            # Wir haben die Taste per Software wieder gedrückt. Unter X11 kommt das echte
            # Loslassen verzögert (Autorepeat-Entprellung) und kann *vor* dem Wiederdrücken
            # beim X-Server gewesen sein → zur Sicherheit noch einmal loslassen. Ein doppeltes
            # Loslassen ist harmlos. Eigener Thread: der Hook darf nicht blockieren.
            threading.Thread(target=self._safe_up, args=(key,), daemon=True).start()

    def restore(self, keys: list[str]) -> None:
        """Losgelassene ``keys`` wieder drücken, sofern der Nutzer sie noch hält."""
        with self._lock:
            self._restored.update(keys)
        pressed = [k for k in keys if k in self._held]
        with self._lock:
            self._restored.difference_update(set(keys) - set(pressed))
        for k in pressed:
            self._backend.key_down(k)
        if needs_mask(pressed):
            self._backend.tap_mask_key()
        # Hat der Nutzer zwischen Prüfung und Drücken losgelassen, wäre die Taste jetzt
        # „hängen geblieben“.
        for k in pressed:
            if k not in self._held:
                with self._lock:
                    self._restored.discard(k)
                self._safe_up(k)

    def _safe_up(self, key: str) -> None:
        try:
            self._backend.key_up(key)
        except Exception:
            log.exception("Modifier %s konnte nicht losgelassen werden", key)
