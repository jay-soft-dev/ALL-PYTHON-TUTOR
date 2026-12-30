product = ["phones", "fan", "AC"]
product_price = [22000, 1500, 35000]

for product, product_price in zip(product, product_price):
    print(f"{product}, {product_price}")
