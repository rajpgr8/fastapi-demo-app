from typing import List, Optional

from app.schemas.item import Item, ItemCreate, ItemUpdate


class ItemService:
    def __init__(self):
        # In-memory storage
        self.fake_items_db: List[Item] = []
        self.current_id = 0

    def get_items(self, skip: int = 0, limit: int = 100) -> List[Item]:
        return self.fake_items_db[skip : skip + limit]

    def get_item(self, item_id: int) -> Optional[Item]:
        for item in self.fake_items_db:
            if item.id == item_id:
                return item
        return None

    def create_item(self, item_create: ItemCreate) -> Item:
        self.current_id += 1
        new_item = Item(id=self.current_id, **item_create.model_dump())
        self.fake_items_db.append(new_item)
        return new_item

    def update_item(self, item_id: int, item_update: ItemUpdate) -> Optional[Item]:
        for i, item in enumerate(self.fake_items_db):
            if item.id == item_id:
                update_data = item_update.model_dump(exclude_unset=True)
                updated_item = item.model_copy(update=update_data)
                self.fake_items_db[i] = updated_item
                return updated_item
        return None

    def delete_item(self, item_id: int) -> bool:
        for i, item in enumerate(self.fake_items_db):
            if item.id == item_id:
                del self.fake_items_db[i]
                return True
        return False


# Singleton instance for in-memory storage consistency
item_service = ItemService()


def get_item_service() -> ItemService:
    return item_service
