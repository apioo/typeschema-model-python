from __future__ import annotations

from pydantic import BaseModel, ConfigDict


# The abstract base type for the types of struct properties, array items and map values. It contains the fields which all of them share.
class PropertyType(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    deprecated: bool | None = None
    description: str | None = None
    nullable: bool | None = None
    type: str
