from typing import List, Optional
from bson import ObjectId
from motor.motor_asyncio import AsyncIOMotorDatabase


COLLECTION = "items"


def _as_model(doc) -> dict:
    if not doc:
        return doc
    doc["id"] = str(doc.pop("_id"))
    return doc


async def create(db: AsyncIOMotorDatabase, data: dict) -> dict:
    res = await db[COLLECTION].insert_one(data)
    doc = await db[COLLECTION].find_one({"_id": res.inserted_id})
    return _as_model(doc)


async def get(db: AsyncIOMotorDatabase, item_id: str) -> Optional[dict]:
    if not ObjectId.is_valid(item_id):
        return None
    doc = await db[COLLECTION].find_one({"_id": ObjectId(item_id)})
    return _as_model(doc)


async def list_many(db: AsyncIOMotorDatabase, skip: int = 0, limit: int = 50) -> List[dict]:
    cur = db[COLLECTION].find({}).skip(skip).limit(limit).sort("_id", -1)
    return [_as_model(d) async for d in cur]


async def update(db: AsyncIOMotorDatabase, item_id: str, data: dict) -> Optional[dict]:
    if not ObjectId.is_valid(item_id):
        return None
    await db[COLLECTION].update_one({"_id": ObjectId(item_id)}, {"$set": data})
    doc = await db[COLLECTION].find_one({"_id": ObjectId(item_id)})
    return _as_model(doc)


async def delete(db: AsyncIOMotorDatabase, item_id: str) -> bool:
    if not ObjectId.is_valid(item_id):
        return False
    res = await db[COLLECTION].delete_one({"_id": ObjectId(item_id)})
    return res.deleted_count == 1
