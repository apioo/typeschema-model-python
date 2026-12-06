from pydantic import BaseModel, Field, GetCoreSchemaHandler, Tag
from pydantic_core import CoreSchema, core_schema
from typing import Any, Dict, Generic, List, Optional, TypeVar, Annotated, Union, Literal
from .scalar_property_type import ScalarPropertyType


# A whole number without a fractional part.
class IntegerPropertyType(ScalarPropertyType):
    type: Literal["integer"] = Field(alias="type")
    default: Optional[int] = Field(default=None, alias="default")


