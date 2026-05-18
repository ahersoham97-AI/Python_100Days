print("Welcome to Python Pizza Deliveries!")
size = input("What size pizza do you want? S, M or L: ")
pepperoni = input("Do you want pepperoni on your pizza? Y or N: ")
extra_cheese = input("Do you want extra cheese? Y or N: ")

# size of pizza
bill=0
if size == "S":
    bill += 15
elif size == "M":
    bill += 20
elif size == "L":
    bill += 25
else:
    print("Sorry you typed wrong inputs")

#pepporoni choice add it to bill
if pepperoni == "Y":
    if size == "S":
        bill += 2
    else:
        bill += 3

# extra cheese price add to bill
if extra_cheese == "Y":
    bill += 1
print(f"Your final bill is: ${bill}.")