from __future__ import annotations

from typing import Literal

from .scalar_property_type import ScalarPropertyType


# A whole number without a fractional part.
class IntegerPropertyType(ScalarPropertyType):
    type: Literal["integer"]
    default: int | None = None
