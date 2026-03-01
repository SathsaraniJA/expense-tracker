from datetime import datetime
from typing import Optional
from enum import Enum

class ExpenseCategory(Enum):
    FOOD = "Food"
    TRANSPORT = "Transport"
    UTILITIES = "Utilities"
    ENTERTAINMENT = "Entertainment"
    HEALTH = "Health"
    OTHER = "Other"

class Expense:
    def __init__(self, amount: float, category: ExpenseCategory, description: str, date: Optional[datetime] = None):
        """
        Initialize a new Expense item.
        
        :param amount: The value of the expense
        :param category: The category, an instance of ExpenseCategory
        :param description: A brief description of the expense
        :param date: The date of the expense (defaults to current time)
        """
        if amount < 0:
            raise ValueError("Expense amount cannot be negative")
            
        self.amount = amount
        self.category = category
        self.description = description
        self.date = date or datetime.now()

    def to_dict(self) -> dict:
        """Serialize expense to a dictionary."""
        return {
            "amount": self.amount,
            "category": self.category.value,
            "description": self.description,
            "date": self.date.isoformat()
        }

    def __repr__(self) -> str:
        return f"<Expense {self.category.name}: ${self.amount} on {self.date.strftime('%Y-%m-%d')}>"
