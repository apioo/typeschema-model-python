from __future__ import annotations

from pydantic import BaseModel, ConfigDict


# The abstract base type for all entries under 'definitions'. A definition is either a struct, a map or an array. It contains the fields which all of them share.
class DefinitionType(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    deprecated: bool | None = None
    description: str | None = None
    type: str
