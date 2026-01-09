# I want all user-based HTTP endpoints to live here
#Set up this module as a FastAPI router
from logging import raiseExceptions

from fastapi import APIRouter, HTTPException
from pydantic import SecretStr

from app.models.user_model import UserModel

#We'll import this in the main to make these endpoints accessible
router = APIRouter(
    prefix="/users", #HTTP requests ending in /users will be directed to this router
    tags=["users"] #This groups this touters endpoints under "users" in the /docs UI
)
#Temporary Database - just a Python map of User Models
user_database = {
    1: UserModel(
        id=1,
        username="EvilJohn",
        password= SecretStr("password"),
        email="eviljohn@gmail.com"
    ),
    2: UserModel(
        id=2,
        username="MaryTheMoney",
        password= SecretStr("password"),
        email="marythemoney@gmail.com"
    ),
    3: UserModel(
        id=3,
        username="DrJamesEvil",
        password= SecretStr("password"),
        email="drjames@gmail.com"
    )
}

#Setting the status code when successfully to 201 that is for created.
#Create new users (POST request)
@router.post("/", status_code=201)
async def create_user(user: UserModel):
    #Todo: uniqueness validation for username (try also add this validation to the email field)
    for existing_user in user_database.values():
        print(f"Existing user: {existing_user}")
        if existing_user.username == user.username:
            raise HTTPException(status_code=400, detail="Username taken. Choose another!")

    #Give the user an auto-incremented  ID
    user.id = len(user_database) + 1

    # Store the user in the "DB"
    user_database[user.id] = user

    return {
        "message": f"{user.username} created successfully",
        "inserted_user":user
    }

#Get all users (GET request)
@router.get("/")
async def get_all_users():
    return user_database

#Delete a specific user by ID (DELETE request + path variable)
#Notice how we include {path variable} in the route request ("/{user_id")
@router.delete("/{user_id")
async def delete_user(user_id: int):
    #Check if the user_id exists
    if user_id in user_database:
        delete_user = user_database.pop(user_id)
        return{
            "message": f"User {delete_user.username} delete successfully!",
            "delete_user": delete_user
        }
    else:
        raise HTTPException(status_code=404, detail="User Id not found. User cannot be deleted!")

#Update a specific user's info by ID (PUT request + path variable)
@router.put("/{user_id")
async def update_user_info(user_id: int, updated_user: UserModel):

    #Check if the user_id exists then update
    if user_id in user_database:

        #Update all the user fields EXCEPT the ID
        user_database[user_id].username = updated_user.username
        user_database[user_id].password = updated_user.password
        user_database[user_id].email = updated_user.email
        return{
            "message": f"{user_database[user_id].username} has been updated!",
            "updated_user": user_database[user_id]
        }
    else:
        raise HTTPException(status_code=404, detail="User ID not found, cannot update!")