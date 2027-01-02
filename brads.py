gadgets = {
    "gadgets_brand": "Apple",
    "gadgets_color": "black",
    "gadgets_size": "Large",
    "gadgets_weight": "500g"
}
gadgets["gadgets_price"] = 999  

print(gadgets["gadgets_brand"])
print(gadgets["gadgets_color"])
print(gadgets.get("gadgets_size"))  
print(gadgets.get("gadgets_weight"))  

print(len(gadgets)) 