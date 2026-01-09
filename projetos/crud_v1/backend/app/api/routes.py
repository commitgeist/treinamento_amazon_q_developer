from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from ..db.mongo import get_database
from ..models.item import ItemCreate, ItemUpdate, ItemDB
from ..repositories import item_repo


router = APIRouter()


@router.post(
    "/items",
    response_model=ItemDB,
    status_code=status.HTTP_201_CREATED,
    tags=["items"],
    summary="Create item",
)
async def create_item(payload: ItemCreate, db=Depends(get_database)):
    doc = await item_repo.create(db, payload.model_dump())
    return ItemDB(**doc)


@router.get(
    "/items",
    response_model=List[ItemDB],
    tags=["items"],
    summary="List items",
)
async def list_items(skip: int = 0, limit: int = 50, db=Depends(get_database)):
    docs = await item_repo.list_many(db, skip, limit)
    return [ItemDB(**d) for d in docs]


@router.get(
    "/items/{item_id}", response_model=ItemDB, tags=["items"], summary="Get item by id"
)
async def get_item(item_id: str, db=Depends(get_database)):
    doc = await item_repo.get(db, item_id)
    if not doc:
        raise HTTPException(status_code=404, detail="Item not found")
    return ItemDB(**doc)


@router.put(
    "/items/{item_id}", response_model=ItemDB, tags=["items"], summary="Update item"
)
async def update_item(item_id: str, payload: ItemUpdate, db=Depends(get_database)):
    update_data = {k: v for k, v in payload.model_dump().items() if v is not None}
    doc = await item_repo.update(db, item_id, update_data)
    if not doc:
        raise HTTPException(status_code=404, detail="Item not found")
    return ItemDB(**doc)


@router.delete(
    "/items/{item_id}", status_code=204, tags=["items"], summary="Delete item"
)
async def delete_item(item_id: str, db=Depends(get_database)):
    ok = await item_repo.delete(db, item_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Item not found")
    return None
