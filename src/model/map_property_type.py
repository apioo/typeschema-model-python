from __future__ import annotations

from typing import Literal

from .collection_property_type import CollectionPropertyType


# A property which holds a map (dictionary) with arbitrary string keys, where all values have the same type.
class MapPropertyType(CollectionPropertyType):
    type: Literal["map"]
