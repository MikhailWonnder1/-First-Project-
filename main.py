import uvicorn
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
from pydantic import BaseModel

app = FastAPI(
        title="Task Manager API",
    description="Учебное приложение для курса по FastAPI",
    version="1.0.0"
)

@app.get("/")
async def root():
    return {"message": "Hello World"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port = 8000, reload = True)


# 1. Модель данных (схема)
# Она гарантирует, что пользователь всегда имеет имя и возраст
class User(BaseModel):
    id: int
    name: str
    age: int

# 2. Наша "База данных"
users_db = [
    {"id": 1, "name": "Alice", "age": 25},
    {"id": 2, "name": "Bob", "age": 30},
]


@app.get("/users")
def get_all_users():
    """Возвращает список всех пользователей"""
    return users_db

@app.get("/users/{user_id}")
def get_user(user_id: int):
    """Возвращает конкретного пользователя по ID"""
    for user in users_db:
        if user["id"] == user_id:
            return user
    # Если не нашли — выдаем ошибку 404
    raise HTTPException(status_code=404, detail="User not found")

@app.post("/users")
def create_user(user: User):
    """Добавляет нового пользователя"""
    # Превращаем модель Pydantic в словарь и добавляем в список
    users_db.append(user.dict())
    return {"message": "User created", "user": user}

@app.put("/users/{user_id}")
def update_user_complete(user_id: int, updated_user: User):
    """Полностью заменяет пользователя с указанным ID"""
    for index, user in enumerate(users_db):
        if user["id"] == user_id:
            # Полная замена элемента списка
            users_db[index] = updated_user.dict()
            return {"message": "User updated completely", "user": updated_user}
    
    raise HTTPException(status_code=404, detail="User not found")


# Модель для обновления (все поля могут быть пустыми)
class UserUpdate(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None

@app.patch("/users/{user_id}")
def update_user_partial(user_id: int, user_update: UserUpdate):
    """Обновляет только переданные поля"""
    for user in users_db:
        if user["id"] == user_id:
            # Если прислали имя — обновляем имя
            if user_update.name is not None:
                user["name"] = user_update.name
            # Если прислали возраст — обновляем возраст
            if user_update.age is not None:
                user["age"] = user_update.age
            return {"message": "User updated partially", "user": user}
            
    raise HTTPException(status_code=404, detail="User not found")

@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    """Удаляет пользователя по ID"""
    for index, user in enumerate(users_db):
        if user["id"] == user_id:
            del users_db[index] # Удаляем из списка
            return {"message": f"User {user_id} deleted"}
            
    raise HTTPException(status_code=404, detail="User not found")

@app.get("/users/{user_id}")
async def read_user(user_id: int):  # Добавили ": int"
    return {"user_id": user_id, "type": str(type(user_id))}

fake_tasks_db = [
    {"task_name": "Task 1"},
    {"task_name": "Task 2"},
    {"task_name": "Task 3"},
    {"task_name": "Task 4"},
    {"task_name": "Task 5"},
    {"task_name": "Task 6"},
    {"task_name": "Task 7"},
    {"task_name": "Task 8"},
    {"task_name": "Task 9"},
    {"task_name": "Task 10"},
]

@app.get("/tasks")
async def get_tasks(limit: int = 10, offset: int = 0, keyword: str | None = None):
    tasks = fake_tasks_db                  # сначала берём все задачи

    if keyword is not None:                # если передали слово, фильтруем
        filtered = []
        for task in tasks:
            if keyword.lower() in task["task_name"].lower():
                filtered.append(task)
        tasks = filtered

    return tasks[offset : offset + limit]  # пагинация после фильтрации

class STask(BaseModel):
    name: str
    description: str
    is_done: bool
    priority: int

