from __future__ import annotations

from typing import Literal

from .collection_property_type import CollectionPropertyType


# A property which holds an ordered list where all items have the same type.
class ArrayPropertyType(CollectionPropertyType):
    type: Literal["array"]
