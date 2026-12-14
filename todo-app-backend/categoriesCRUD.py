from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel
from uuid import uuid4

router = APIRouter(prefix="/categories", tags=["Categories"])

class CategorySchema(BaseModel):
    id: str
    name: str

class CategoryCreate(BaseModel):
    name: str

class CategoryUpdate(BaseModel):
    name: str | None = None

categories: list[CategorySchema] = []

@router.get("/")
def read_categories() -> list[CategorySchema]:
    return categories

@router.post("/", status_code=status.HTTP_201_CREATED)
def create_category(payload: CategoryCreate):
    new_category = CategorySchema(id=str(uuid4()), name=payload.name)
    categories.append(new_category)
    return new_category

@router.patch("/{category_id}", status_code=status.HTTP_202_ACCEPTED)
def update_category(payload: CategoryUpdate, category_id: str):
    for category in categories:
        if category.id == category_id:
            if category.name:
                category.name = payload.name
        return category
    raise HTTPException(status_code=404, detail="Category not found")

@router.delete("/{category_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_category(category_id: str):
    for category in categories:
        if category.id == category_id:
            categories.remove(category)