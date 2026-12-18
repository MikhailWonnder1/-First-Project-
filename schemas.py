from pydantic import BaseModel, Field

class STaskAdd(BaseModel):
    # Имя не может быть короче 2 символов и длиннее 100
    #Чтобы сказать: "Поле ОБЯЗАТЕЛЬНОЕ, но у него есть правила валидации", используется специальный объект — Многоточие (...).
    name: str = Field(
        ...,
        min_length=2,
        max_length=100,
        description="Название задачи"
    )


    description: str | None = Field(
        default=None, 
        title="Детали задачи",
        description="Здесь можно добавить **подробное** описание до 1000 знаков"
    )
    is_done: bool = False
    # Приоритет от 1 до 10
    priority: int = Field(ge=1, le=10)