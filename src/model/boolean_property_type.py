from __future__ import annotations

from typing import Literal

from .scalar_property_type import ScalarPropertyType


# A boolean value: true or false.
class BooleanPropertyType(ScalarPropertyType):
    type: Literal["boolean"]
    default: bool | None = None
