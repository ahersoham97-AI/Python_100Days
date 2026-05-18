print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))
bill = 0

if height >= 120:
    print("You can ride the rollercoaster")
    age = int(input("What is your age? "))
    if age <= 12:
        bill = 5
        print("Please pay $5.")
    elif age <= 18:
        bill = 7
        print("Please pay $7.")
    else:
        print("Please pay $12.")
        bill = 12
    Wants_photo = input("Do you want to take a photo? Type y for yes and n for No.")
    if Wants_photo  == "y":
        bill +=3
        print(f"your bill is:${bill}")


else:
    print("Sorry you have to grow taller before you can ride.")
