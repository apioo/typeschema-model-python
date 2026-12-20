from __future__ import annotations

from typing import Literal

from .collection_definition_type import CollectionDefinitionType


# An ordered list where all items have the same type.
class ArrayDefinitionType(CollectionDefinitionType):
    type: Literal["array"]
