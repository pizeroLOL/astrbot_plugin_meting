from typing import Annotated

from pydantic import BaseModel, Field


class Simple(BaseModel):
    t: Annotated[int, Field(ge=5, le=30)]


# Simple(t=3)
print(Simple(t=5), Simple(t=6), Simple(t=30))
# Simple(t=31)
