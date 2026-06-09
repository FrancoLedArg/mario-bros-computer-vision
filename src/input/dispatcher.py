import time

from hands.recognizer.state import GestureState
from input.bindings import LEFT_BINDINGS, RIGHT_BINDINGS
from input.keyboard import KeyboardController

_TAP_COOLDOWN_S = 0.2


class GestureKeyboardDispatcher:
    def __init__(self, keyboard: KeyboardController | None = None) -> None:
        self._keyboard = keyboard or KeyboardController()
        self._held_left: frozenset[str] = frozenset()
        self._prev_right_primary: str = "none"
        self._last_tap_at: float = 0.0

    def update_left(self, state: GestureState) -> None:
        binding = LEFT_BINDINGS.get(state.primary)
        desired = binding.keys if binding and binding.mode == "hold" else frozenset()
        self._sync_hold(self._held_left, desired)
        self._held_left = desired

    def update_right(self, state: GestureState) -> None:
        binding = RIGHT_BINDINGS.get(state.primary)
        if (
            binding
            and binding.mode == "tap"
            and state.primary != self._prev_right_primary
            and time.monotonic() - self._last_tap_at >= _TAP_COOLDOWN_S
        ):
            self._keyboard.tap_many(binding.keys)
            self._last_tap_at = time.monotonic()
        self._prev_right_primary = state.primary

    def clear_left(self) -> None:
        self._sync_hold(self._held_left, frozenset())
        self._held_left = frozenset()

    def clear_right(self) -> None:
        self._prev_right_primary = "none"

    def release_all(self) -> None:
        self._keyboard.release_all()
        self._held_left = frozenset()
        self._prev_right_primary = "none"

    def _sync_hold(self, held: frozenset[str], desired: frozenset[str]) -> None:
        for key in held - desired:
            self._keyboard.release(key)
        for key in desired - held:
            self._keyboard.press(key)
