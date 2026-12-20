from __future__ import annotations

from .property_type import PropertyType


# The abstract base type for properties which hold a single simple value: string, integer, number or boolean.
class ScalarPropertyType(PropertyType):
    pass
