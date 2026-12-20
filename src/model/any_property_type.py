from __future__ import annotations

from typing import Literal

from .property_type import PropertyType


# A property which accepts any JSON value: object, array, string, number, boolean or null.
class AnyPropertyType(PropertyType):
    type: Literal["any"]
