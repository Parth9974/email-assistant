from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.crud import task as task_crud
from app import schemas

router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"]
)


@router.post("/", response_model=schemas.TaskResponse)
def create_task(
    task: schemas.TaskCreate,
    db: Session = Depends(get_db)
):
    return task_crud.create_task(db, task)


@router.get("/", response_model=list[schemas.TaskResponse])
def get_tasks(db: Session = Depends(get_db)):
    return task_crud.get_tasks(db)


@router.get("/{task_id}", response_model=schemas.TaskResponse)
def get_task(
    task_id: int,
    db: Session = Depends(get_db)
):
    task = task_crud.get_task(db, task_id)

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task


@router.get("/email/{email_id}", response_model=list[schemas.TaskResponse])
def get_tasks_by_email(
    email_id: int,
    db: Session = Depends(get_db)
):
    return task_crud.get_tasks_by_email(db, email_id)


@router.put("/{task_id}", response_model=schemas.TaskResponse)
def update_task(
    task_id: int,
    task: schemas.TaskCreate,
    db: Session = Depends(get_db)
):
    updated_task = task_crud.update_task(
        db,
        task_id,
        task
    )

    if not updated_task:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return updated_task


@router.delete("/{task_id}", response_model=schemas.TaskResponse)
def delete_task(
    task_id: int,
    db: Session = Depends(get_db)
):
    deleted_task = task_crud.delete_task(
        db,
        task_id
    )

    if not deleted_task:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return deleted_task