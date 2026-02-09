from fastapi import APIRouter, HTTPException, status, Depends
from typing import List

from app.schemas.item import Item, ItemCreate, ItemUpdate
from app.services.item_service import ItemService, get_item_service

router = APIRouter()


@router.post("/", response_model=Item, status_code=status.HTTP_201_CREATED)
async def create_item(
    item: ItemCreate, service: ItemService = Depends(get_item_service)
):
    return service.create_item(item)


@router.get("/", response_model=List[Item])
async def read_items(
    skip: int = 0, limit: int = 100, service: ItemService = Depends(get_item_service)
):
    return service.get_items(skip=skip, limit=limit)


@router.get("/{item_id}", response_model=Item)
async def read_item(item_id: int, service: ItemService = Depends(get_item_service)):
    item = service.get_item(item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@router.put("/{item_id}", response_model=Item)
async def update_item(
    item_id: int,
    item_update: ItemUpdate,
    service: ItemService = Depends(get_item_service),
):
    updated_item = service.update_item(item_id, item_update)
    if updated_item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return updated_item


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_item(item_id: int, service: ItemService = Depends(get_item_service)):
    success = service.delete_item(item_id)
    if not success:
        raise HTTPException(status_code=404, detail="Item not found")
