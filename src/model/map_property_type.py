from pydantic import BaseModel, Field, GetCoreSchemaHandler, Tag
from pydantic_core import CoreSchema, core_schema
from typing import Any, Dict, Generic, List, Optional, TypeVar, Annotated, Union, Literal
from .collection_property_type import CollectionPropertyType


# A property which holds a map (dictionary) with arbitrary string keys, where all values have the same type.
class MapPropertyType(CollectionPropertyType):
    type: Literal["map"] = Field(alias="type")


