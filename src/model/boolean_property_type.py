from pydantic import BaseModel, Field, GetCoreSchemaHandler, Tag
from pydantic_core import CoreSchema, core_schema
from typing import Any, Dict, Generic, List, Optional, TypeVar, Annotated, Union, Literal
from .scalar_property_type import ScalarPropertyType


# A boolean value: true or false.
class BooleanPropertyType(ScalarPropertyType):
    type: Literal["boolean"] = Field(alias="type")
    default: Optional[bool] = Field(default=None, alias="default")


