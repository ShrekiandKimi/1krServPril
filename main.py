from fastapi import FastAPI
from fastapi.responses import FileResponse  # правильный импорт
from models import User, UserAge, Feedback, Numbers
import uvicorn
from typing import List

app = FastAPI(
    title="Контрольная работа №1",
    description="Пример решения всех заданий"
)

user_db = User(id=1, name="Иван Иванов")
feedbacks_db: List[Feedback] = []


@app.get("/")
async def root():
    return FileResponse("index.html")

@app.post("/calculate")
async def calculate(numbers: Numbers):
    return {"result": numbers.num1 + numbers.num2}

@app.get("/users")
async def get_user():
    return user_db

@app.post("/user")
async def check_user(user: UserAge):
    is_adult = user.age >= 18
    return {
        "name": user.name,
        "age": user.age,
        "is_adult": is_adult
    }

@app.post("/feedback")
async def create_feedback(feedback: Feedback):
    feedbacks_db.append(feedback)
    return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}

@app.get("/feedbacks", response_model=List[Feedback])
async def get_feedbacks():
    return feedbacks_db

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)