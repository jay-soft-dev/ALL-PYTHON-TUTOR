# import json
# from pathlib import Path

# DATA_FILE = Path(__file__).with_name("expenses.json")

# def load_expenses():
#     try:
#         with DATA_FILE.open("r", encoding="utf-8") as f:
#             data = json.load(f)
#             return data if isinstance(data, list) else []
#     except (FileNotFoundError, json.JSONDecodeError):
#         return []

# def save_expenses(expenses):
#     with DATA_FILE.open("w", encoding="utf-8") as f:
#         json.dump(expenses, f, indent=2, ensure_ascii=False)

# def add_expense(item, amount, category="general"):
#     if amount <= 0:
#         raise ValueError("Amount must be greater than 0")
#     expenses = load_expenses()
#     expenses.append({
#         "item": item.strip(),
#         "amount": amount,
#         "category": category.strip().lower()
#     })
#     save_expenses(expenses)
#     return expenses

# def totals_by_category(expenses):
#     categories = {e["category"] for e in expenses}
#     return {
#         cat: sum(e["amount"] for e in expenses if e["category"] == cat)
#         for cat in categories
#     }

# if __name__ == "__main__":
#     add_expense("chai", 10, "food")
#     add_expense("bus", 550, "travel")
#     add_expense("lunch", 550, "food")

#     expenses = load_expenses()
#     print("Count:", len(expenses))
#     print("Totals:", totals_by_category(expenses))
#     print("Sorted by amount:", sorted(expenses, key=lambda e: e["amount"]))