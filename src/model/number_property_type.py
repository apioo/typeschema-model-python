from pydantic import BaseModel, Field, GetCoreSchemaHandler, Tag
from pydantic_core import CoreSchema, core_schema
from typing import Any, Dict, Generic, List, Optional, TypeVar, Annotated, Union, Literal
from .scalar_property_type import ScalarPropertyType


# A number which can have a fractional part (floating-point or decimal).
class NumberPropertyType(ScalarPropertyType):
    type: Literal["number"] = Field(alias="type")
    default: Optional[float] = Field(default=None, alias="default")


