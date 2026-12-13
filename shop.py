print("welcome to my shop")

name=input("what is your name")
print(f"Hello,{name}")

Item1=input("what is item 1?")
price1=float(input("price of item 1?"))
qty1=int(input("how many of item 1?"))

Item2=input("what is item 2?")
price2=float(input("price of item 2?"))
qty2=int(input("how many of 2?"))

total=(price1*qty1)+(price2*qty2)
print(f"total to pay:GHC{total}")

paid=float(input("how much did the customer pay"))
change=paid-total
print(f"change to give:GHC{change}")

