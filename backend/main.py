from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
from models import Expense, ExpenseCategory

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

expenses_db: List[Expense] = []

class ExpenseCreate(BaseModel):
    amount: float
    category: str
    description: str

@app.post("/expenses")
def create_expense(expense: ExpenseCreate):
    category_enum = ExpenseCategory(expense.category)
    new_expense = Expense(
        amount=expense.amount,
        category=category_enum,
        description=expense.description
    )
    expenses_db.append(new_expense)
    return new_expense.to_dict()

@app.get("/expenses")
def get_expenses():
    return [expense.to_dict() for expense in expenses_db]
