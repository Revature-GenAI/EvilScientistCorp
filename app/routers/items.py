#Check users.py for relevant comments
from fastapi import APIRouter, HTTPException

from app.models.items_model import ItemModel

#Setting router and initializing
router = APIRouter(
    prefix="/items",
    tags=["items"]
)

#Temporary DB of Evil Items
item_database = {
    1: ItemModel(
        id=1,
        name="Moon Vaporizer",
        description="Vaporizes moons",
        inventory=2,
        price=20000.00,
    ),
    2: ItemModel(
        id=2,
        name="Embarrassing Moment Rememberizer",
        description="Reminds victims of the incident from kindergarten",
        inventory=5,
        price=49.9,
    ),
    3: ItemModel(
        id=3,
        name="Cauliflowerizer",
        description="Turns mashed potatoes into mashed cauliflower",
        inventory=25,
        price=19.99,
    )
}

#Get all items (GET request)
@router.get("/")
async def get_all_items():
    return item_database

#Decrement from item inventory (PATCH request)
#This function only updates inventory, so it should be a PATCH request
@router.patch("/{item_id}/decrement_inventory/{amount}")
async def decrement_from_inventory(item_id: int, amount: int):
    #Check if item exists
    if item_id in item_database:
        new_amount = item_database[item_id].inventory - amount
        #Check if inventory won't be negative after subtraction
        if new_amount > 0:
            #Then decrement from inventory and return message with te new inventory
            item_database[item_id].inventory = new_amount
            return {
                "message": f"Item {item_database[item_id].name} with ID {item_id} successfully updated!",
                "inventory": item_database[item_id].inventory
            }
        raise HTTPException(status_code=409, detail=f"Item with id {item_id} has insufficient inventory!")
    raise HTTPException(status_code=404, detail=f"Item with id {item_id} not found!")

# Display a variable amount of map elements (GET request with query params)
@router.get("/some_items")
async def get_some_items(limit:int=1):
    return list(item_database.values())[:limit]