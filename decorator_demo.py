# def logger(func):
#     def wrapper(*args, **kwargs):
#         print(f"Running: {func.__name__}")
#         result = func(*args, **kwargs)
#         print("Done")
#         return result
#     return wrapper

# @logger
# def add_expense(item, amount):
#     return f"{item}: ₹{amount}"

# print(add_expense("chai", 20))
# print(add_expense("petrol", 100))
# print(add_expense ("fruit", 150))