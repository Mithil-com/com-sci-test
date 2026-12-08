name = input("Enter your name:")
ticketclass = input("Enter your ticket class:")
baggageweight = int(input("Enter your baggage weight:"))
numofadditionalbags = int(input("Enter your number of additional bags:"))
LPMs = input("Enter your LPMs yes or no:")

if ticketclass == "economy":
    excessbagweight = 23 - baggageweight
    print("bag weight allowed is 23 kg")
elif ticketclass == "buisness":
    excessbagweight = 30 - baggageweight
    print("bag weight allowed is 30 kg")
elif ticketclass == "first class":
    excessbagweight = 40 - baggageweight
    print("bag weight allowed is 40 kg")

excessfee = excessbagweight * 15

additionalbagfee = numofadditionalbags * 50


total = excessfee + additionalbagfee

if LPMs == "yes":
    newtotal = total - total * 0.15
else:
     newtotal = total

print(newtotal)






