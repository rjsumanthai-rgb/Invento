# routers.py
from typing import List
from fastapi import APIRouter
from APP.models.models import InventoryItem
import APP.services.services as services

router = APIRouter()

@router.get("/products", response_model=List[InventoryItem])
def list_items():
    return services.get_all_items_service()


@router.get("/products/{item_id}", response_model=InventoryItem)
def get_item(item_id: int):
    return services.get_item_by_id_service(item_id)
