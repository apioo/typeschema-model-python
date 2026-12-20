from __future__ import annotations

from typing import Literal

from .scalar_property_type import ScalarPropertyType


# A text value, optionally with a specific format.
class StringPropertyType(ScalarPropertyType):
    type: Literal["string"]
    default: str | None = None
    format: str | None = None
