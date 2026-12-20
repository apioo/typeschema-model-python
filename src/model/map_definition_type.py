from __future__ import annotations

from typing import Literal

from .collection_definition_type import CollectionDefinitionType


# A map (dictionary) with arbitrary string keys, where all values have the same type.
class MapDefinitionType(CollectionDefinitionType):
    type: Literal["map"]
