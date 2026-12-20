from __future__ import annotations

from typing import Literal

from .scalar_property_type import ScalarPropertyType


# A number which can have a fractional part (floating-point or decimal).
class NumberPropertyType(ScalarPropertyType):
    type: Literal["number"]
    default: float | None = None
