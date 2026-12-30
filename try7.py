try:
    model = "samsung, oppo, apple"
    manifaturing = "2026"
    for model in mod:
        print("mod")
except ValueError:
     print("model not found please try again")

else:
    print("model found success",model)

finally:
    print("exite")
