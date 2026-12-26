import json

expense = {"item": "chai", "amount": 20, "offline": True}

json_text = json.dumps(expense, indent=2)
print(json_text)