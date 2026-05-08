actualcost=float(input("please enter the actual cost of the item "))
saleamount=float(input("please enter the selling cost of the item"))

if (saleamount > actualcost):
    amount=saleamount-actualcost
    print ("total profit={0}".format (amount))
else:
    print ("no profit!!!")    