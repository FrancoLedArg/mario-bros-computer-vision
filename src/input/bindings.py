from dataclasses import dataclass
from typing import Literal


@dataclass(frozen=True)
class KeyBinding:
    keys: frozenset[str]
    mode: Literal["hold", "tap"]


LEFT_BINDINGS: dict[str, KeyBinding] = {
    "left": KeyBinding(frozenset({"left"}), mode="hold"),
    "right": KeyBinding(frozenset({"right"}), mode="hold"),
    "up": KeyBinding(frozenset({"up"}), mode="hold"),
    "fist": KeyBinding(frozenset({"down"}), mode="hold"),
}

RIGHT_BINDINGS: dict[str, KeyBinding] = {
    "pinch": KeyBinding(frozenset({"z"}), mode="tap"),
    "power_pinch": KeyBinding(frozenset({"z", "x"}), mode="tap"),
}
