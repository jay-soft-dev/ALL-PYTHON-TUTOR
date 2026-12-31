amounts = [20, 80, 150, 300]
with_gst = [amt + 10 for amt in amounts]
high_expenses = [amt for amt in amounts if amt >= 100]

print(with_gst)       # [30, 90, 160, 310]
print(high_expenses)  # [150, 300]