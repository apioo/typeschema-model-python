from __future__ import annotations

from typing import Literal

from .property_type import PropertyType


# A reference to a type which is defined under 'definitions', either in this document or in an imported one.
class ReferencePropertyType(PropertyType):
    type: Literal["reference"]
    target: str | None = None
    template: dict[str, str] | None = None
