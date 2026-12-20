from __future__ import annotations

from typing import TYPE_CHECKING, Annotated, Union

from pydantic import BaseModel, ConfigDict, Field

if TYPE_CHECKING:
    from .array_definition_type import ArrayDefinitionType
    from .map_definition_type import MapDefinitionType
    from .struct_definition_type import StructDefinitionType


# The top-level object of a TypeSchema document. It contains the imports, the definitions and the name of the root definition.
class TypeSchema(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    definitions: dict[str, Annotated[Union["ArrayDefinitionType", "MapDefinitionType", "StructDefinitionType"], Field(discriminator="type")]]
    import_: dict[str, str] | None = Field(default=None, alias="import")
    root: str | None = None
