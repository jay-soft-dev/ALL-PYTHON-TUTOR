class product:
    def __init__(self, item, amount ):
        self. item = item
        self. amount = amount

    def __str__(self):
        return f"{self.item} = {self.amount}"

e1 = product ("bike", 200000)
e2 = product ("refrigetor", 50000)
 
print(e1)
print(e2)
