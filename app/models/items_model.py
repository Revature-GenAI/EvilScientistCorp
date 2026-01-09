#Check user_model for relevant  notes
from typing import Annotated

from pydantic import BaseModel, Field


class ItemModel(BaseModel):
    #Optional - another way to make this value optional
    #LIke setting ="None" like we did in UserModel
    #ge = greater than or equal to
    #le= less than or equal to
    id: Annotated[int, Field(gt=0)] = None
    name: Annotated[str, Field(min_length=3, max_length=50)]
    description: Annotated[str, Field(min_length=10, max_length=100)]
    inventory: Annotated[int, Field(ge=0, le=101)]
    price: Annotated[float, Field(gt=0)]