class Expense:
    def __init__(self, item, amount):
        self.item = item      # ya object cha item
        self.amount = amount  # ya object cha amount

    def __str__(self):
        return f"{self.item} = ₹{self.amount}"

e1 = Expense("GREEN TEA", 20)
e2 = Expense("train", 80)

print(e1)  # chai = ₹20
print(e2)  # bus = ₹80