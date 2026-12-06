from pydantic import BaseModel, Field, GetCoreSchemaHandler, Tag
from pydantic_core import CoreSchema, core_schema
from typing import Any, Dict, Generic, List, Optional, TypeVar, Annotated, Union, Literal
from .property_type import PropertyType


# A property which accepts any JSON value: object, array, string, number, boolean or null.
class AnyPropertyType(PropertyType):
    type: Literal["any"] = Field(alias="type")


