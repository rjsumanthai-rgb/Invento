# repository.py
from APP.models.models import InventoryItem


my_data = {1: {"id": 1, "name": "Laptop", "quantity": 50, "price": 999},
           2: {"id": 2, "name": "printer", "quantity": 30, "price": 90},
           3: {"id": 3, "name": "Monitor", "quantity": 150, "price": 120}}


def get_all_items_db() -> list:
    return list(my_data.values())


def get_item_by_id_db(item_id: int) -> dict:
    return my_data.get(item_id)

