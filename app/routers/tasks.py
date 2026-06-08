from fastapi import APIRouter, HTTPException, Depends, status
from app.database import db
from app.models import TaskCreate, TaskUpdate
from app.auth import get_current_user_id
from bson import ObjectId

router = APIRouter(prefix="/tasks", tags=["Tasks"])

def serialize_task(task: dict) -> dict:
    task["id"] = str(task["_id"])
    del task["_id"]
    return task

@router.get("/")
async def get_tasks(user_id: str = Depends(get_current_user_id)):
    tasks = await db.tasks.find({"user_id": user_id}).to_list(100)
    return [serialize_task(t) for t in tasks]

@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_task(task: TaskCreate, user_id: str = Depends(get_current_user_id)):
    task_dict = task.dict()
    task_dict["user_id"] = user_id
    result = await db.tasks.insert_one(task_dict)
    return {"message": "Task criada com sucesso", "id": str(result.inserted_id)}

@router.put("/{task_id}")
async def update_task(task_id: str, task: TaskUpdate, user_id: str = Depends(get_current_user_id)):
    update_data = {k: v for k, v in task.dict().items() if v is not None}
    if not update_data:
        raise HTTPException(status_code=400, detail="Nenhum dado para atualizar")
    result = await db.tasks.update_one(
        {"_id": ObjectId(task_id), "user_id": user_id},
        {"$set": update_data}
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Task não encontrada")
    return {"message": "Task atualizada com sucesso"}

@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(task_id: str, user_id: str = Depends(get_current_user_id)):
    result = await db.tasks.delete_one({"_id": ObjectId(task_id), "user_id": user_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Task não encontrada")
