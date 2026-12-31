try:
    amount = int("50")
    result = 100 / amount
except ValueError:
    print("Number format chukla aahe")
except ZeroDivisionError:
    print("Zero ne bhag deta yet nahi")
else:
    print("Success:", result)
finally:
    print("Block purna zhala")