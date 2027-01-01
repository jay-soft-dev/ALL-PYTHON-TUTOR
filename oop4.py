class Expense:
    def __init__(self, item: str, amount: float, category: str = "general"):
        if amount <= 0:
            raise ValueError("Amount must be greater than 0")
        self.item = item.strip()
        self.amount = amount
        self.category = category.strip().lower()

    def to_dict(self) -> dict:
        return {
            "item": self.item,
            "amount": self.amount,
            "category": self.category,
        }

    def __str__(self) -> str:
        return f"{self.item} ({self.category}) - ₹{self.amount}"

e1 = Expense("green tea", 20, "food")
print(e1)            # chai (food) - ₹20
print(e1.to_dict())  # {'item': 'chai', 'amount': 20, 'category': 'food'}