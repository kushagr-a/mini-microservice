
from pydantic import BaseModel, Field
from typing import Optional


class ProductCreate(BaseModel):
    name: str = Field(min_length=2)
    description: Optional[str] = None
    price: float = Field(gt=0)
    stock: int = Field(ge=0)


class ProductResponse(BaseModel):
    id: str
    name: str
    description: Optional[str] = None
    price: float
    stock: int


class ProductCreateResponse(BaseModel):
    message: str
    product: ProductResponse


class ProductUpdateResponse(BaseModel):
    message: str
    product: ProductResponse


class ProductDeleteResponse(BaseModel):
    message: str
    Id: str

class ProductUpdate(BaseModel):
    name: Optional[str] = Field(min_length=2)
    description: Optional[str] = None
    price: Optional[float] = Field(gt=0)
    stock: Optional[int] = Field(ge=0)