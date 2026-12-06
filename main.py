import uvicorn
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional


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