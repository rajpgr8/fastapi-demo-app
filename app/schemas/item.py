from pydantic import BaseModel, Field
from typing import Optional


class ItemBase(BaseModel):
    title: str = Field(
        ..., min_length=3, max_length=50, description="The title of the item"
    )
    description: Optional[str] = Field(
        None, max_length=300, description="A description of the item"
    )


class ItemCreate(ItemBase):
    pass


class ItemUpdate(ItemBase):
    title: Optional[str] = Field(
        None, min_length=3, max_length=50, description="The title of the item"
    )


class Item(ItemBase):
    id: int

    model_config = {"from_attributes": True}
