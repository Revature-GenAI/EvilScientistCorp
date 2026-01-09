#This Model class helps us Model data that we'll use throughout the app
from typing import Annotated

from pydantic import BaseModel, Field, StringConstraints, SecretStr

# Define the email regex pattern
EMAIL_REGEX = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"

#Notice the use of data types StrictInt and StringConstraints
#They help us enforce constraints (or rules) on the data
class UserModel(BaseModel):
    #gt means "greater than" 0
    # = None: this field is optional when creating a user ( it gets overwritten)
    id: Annotated[int, Field(strict=True, gt=0)] = None
    username: Annotated[str, StringConstraints(min_length=5, strip_whitespace=True, max_length=15)]
    password: Annotated[SecretStr, StringConstraints(strict=True, min_length=8)]
    email: Annotated[str, StringConstraints(strict=True, min_length=8, pattern=EMAIL_REGEX)]
