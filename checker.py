# def check_amount(func):
#     def wrapper(amount):
#         if amount > 0:
#            return func(amount)
#         else:
#           print("invalide amount")
#     return wrapper

# @check_amount
# def save_expense(amount):
#     return f"Saved ₹{amount}"

# print(save_expense(150))  # Saved ₹150
# save_expense(-20)         # Invalid amount