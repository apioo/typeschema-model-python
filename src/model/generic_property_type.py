from __future__ import annotations

from typing import Literal

from .property_type import PropertyType


# A placeholder for a type which is not fixed yet. The concrete type is chosen through the 'template' of a reference which points to the surrounding definition.
class GenericPropertyType(PropertyType):
    type: Literal["generic"]
    name: str | None = None
