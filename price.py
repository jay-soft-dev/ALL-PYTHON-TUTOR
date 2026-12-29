fix_amount = [500, 400, 800, 250]
with_gst = [amt + 10 for amt in fix_amount]
high_expenses = [amt for amt in fix_amount if amt <=100]

print(with_gst)
print(high_expenses)