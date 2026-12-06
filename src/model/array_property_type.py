from pydantic import BaseModel, Field, GetCoreSchemaHandler, Tag
from pydantic_core import CoreSchema, core_schema
from typing import Any, Dict, Generic, List, Optional, TypeVar, Annotated, Union, Literal
from .collection_property_type import CollectionPropertyType


# A property which holds an ordered list where all items have the same type.
class ArrayPropertyType(CollectionPropertyType):
    type: Literal["array"] = Field(alias="type")


