items = ["pizza", "burgure", "pop corns"]
price = [250, 200, 50]

expense_map = {items: price for items, price in zip(items, price)}
print(expense_map)