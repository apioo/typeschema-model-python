from pydantic import BaseModel, Field, GetCoreSchemaHandler, Tag
from pydantic_core import CoreSchema, core_schema
from typing import Any, Dict, Generic, List, Optional, TypeVar, Annotated, Union, Literal
from .collection_definition_type import CollectionDefinitionType


# A map (dictionary) with arbitrary string keys, where all values have the same type.
class MapDefinitionType(CollectionDefinitionType):
    type: Literal["map"] = Field(alias="type")


