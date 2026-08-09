from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.dependencies.auth import get_current_user
from app.models.user import User
from app.schemas.todo import TodoCreate, TodoUpdate, TodoResponse
from app.services.todo_service import TodoService
from app.exceptions.http import NotFoundException

router = APIRouter(prefix="/todos", tags=["Todos"])

@router.post("/", response_model=TodoResponse, status_code=status.HTTP_201_CREATED)
def create_todo(
    todo_in: TodoCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Create a new to-do item for current user.
    """
    return TodoService.create_todo(db=db, user_id=current_user.id, todo_in=todo_in)

@router.get("/", response_model=List[TodoResponse])
def get_todos(
    is_completed: Optional[bool] = Query(None, description="Filter by completion status"),
    search: Optional[str] = Query(None, description="Search term for title or description"),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Retrieve current user's to-do items with optional filters.
    """
    return TodoService.get_todos(
        db=db,
        user_id=current_user.id,
        is_completed=is_completed,
        search=search,
        skip=skip,
        limit=limit
    )

@router.get("/{todo_id}", response_model=TodoResponse)
def get_todo(
    todo_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get a specific to-do item by ID.
    """
    todo = TodoService.get_todo_by_id(db=db, user_id=current_user.id, todo_id=todo_id)
    if not todo:
        raise NotFoundException(message="Todo item not found", error_code="TODO_NOT_FOUND")
    return todo

@router.patch("/{todo_id}", response_model=TodoResponse)
def update_todo(
    todo_id: int,
    todo_in: TodoUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Update a to-do item.
    """
    todo = TodoService.update_todo(db=db, user_id=current_user.id, todo_id=todo_id, todo_in=todo_in)
    if not todo:
        raise NotFoundException(message="Todo item not found", error_code="TODO_NOT_FOUND")
    return todo

@router.delete("/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(
    todo_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Delete a to-do item.
    """
    success = TodoService.delete_todo(db=db, user_id=current_user.id, todo_id=todo_id)
    if not success:
        raise NotFoundException(message="Todo item not found", error_code="TODO_NOT_FOUND")
    return None
