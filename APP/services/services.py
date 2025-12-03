# services.py
from typing import List
from fastapi import HTTPException
from APP.models.models import InventoryItem
import APP.repository.repository as repo

def get_all_items_service() -> List[InventoryItem]:
    items_data = repo.get_all_items_db()
    return [InventoryItem(**item) for item in items_data]

def get_item_by_id_service(item_id: int) -> InventoryItem:
    item_data = repo.get_item_by_id_db(item_id)
    if item_data == None:
        raise HTTPException(status_code=404, detail="Item not found")
    return InventoryItem(**item_data)
