from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import or_
from app.models.todo import Todo
from app.schemas.todo import TodoCreate, TodoUpdate

class TodoService:
    @staticmethod
    def create_todo(db: Session, user_id: int, todo_in: TodoCreate) -> Todo:
        todo = Todo(
            **todo_in.model_dump(),
            user_id=user_id
        )
        db.add(todo)
        db.commit()
        db.refresh(todo)
        return todo

    @staticmethod
    def get_todos(
        db: Session,
        user_id: int,
        is_completed: Optional[bool] = None,
        search: Optional[str] = None,
        skip: int = 0,
        limit: int = 100
    ) -> List[Todo]:
        query = db.query(Todo).filter(Todo.user_id == user_id)

        if is_completed is not None:
            query = query.filter(Todo.is_completed == is_completed)
        if search:
            query = query.filter(
                or_(
                    Todo.title.ilike(f"%{search}%"),
                    Todo.description.ilike(f"%{search}%")
                )
            )

        return query.order_by(Todo.created_at.desc()).offset(skip).limit(limit).all()

    @staticmethod
    def get_todo_by_id(db: Session, user_id: int, todo_id: int) -> Optional[Todo]:
        return db.query(Todo).filter(Todo.id == todo_id, Todo.user_id == user_id).first()

    @staticmethod
    def update_todo(db: Session, user_id: int, todo_id: int, todo_in: TodoUpdate) -> Optional[Todo]:
        todo = TodoService.get_todo_by_id(db, user_id, todo_id)
        if not todo:
            return None

        update_data = todo_in.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(todo, key, value)

        db.commit()
        db.refresh(todo)
        return todo

    @staticmethod
    def delete_todo(db: Session, user_id: int, todo_id: int) -> bool:
        todo = TodoService.get_todo_by_id(db, user_id, todo_id)
        if not todo:
            return False

        db.delete(todo)
        db.commit()
        return True
