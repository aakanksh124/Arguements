def tip_waiter(amt,per):
    tip = (amt*per)/100
    tamt = amt + tip
    print("The bill amount: ", amt)
    print("The tip", round(tip,2))
    print("The total amt: ", round(tamt,2))

tip_waiter(500,5)
