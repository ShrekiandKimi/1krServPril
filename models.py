from pydantic import BaseModel, Field, field_validator
import re


class Numbers(BaseModel):
    num1: int
    num2: int


class User(BaseModel):
    id: int
    name: str

class UserAge(BaseModel):
    name: str
    age: int

class Feedback(BaseModel):
    name: str = Field(
        ..., 
        min_length=2, 
        max_length=50, 
        description="Имя пользователя, от 2 до 50 символов"
    )
    message: str = Field(
        ..., 
        min_length=10, 
        max_length=500, 
        description="Сообщение, от 10 до 500 символов"
    )

    @field_validator('message')
    def check_bad_words(cls, v):
        
        bad_words = ['крингк', 'рофл', 'вайб']
        lower_msg = v.lower()
        for word in bad_words:
          
            if re.search(r'\b' + re.escape(word) + r'\b', lower_msg):
                raise ValueError('Использование недопустимых слов')
        return v