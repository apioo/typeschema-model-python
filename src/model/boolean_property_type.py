from pydantic import BaseModel, Field, GetCoreSchemaHandler, Tag
from pydantic_core import CoreSchema, core_schema
from typing import Any, Dict, Generic, List, Optional, TypeVar, Annotated, Union, Literal
from .scalar_property_type import ScalarPropertyType


# Represents a boolean true or false value.
class BooleanPropertyType(ScalarPropertyType):
    type: Literal["boolean"] = Field(alias="type")
    default: Optional[bool] = Field(default=None, alias="default")


