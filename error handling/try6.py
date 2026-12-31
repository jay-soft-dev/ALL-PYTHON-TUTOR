try :
    price = int("5000")
    value = 250 / price
except ValueError:
    print("they value is outoff rang please enter valide value")
except ZeroDivisionError:
    print("this division is not posible")
else:
    print("program is success",value)
finally:
    print("all done")


                
