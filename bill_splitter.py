try:
    total_bill = float(input("Enter total bill amount: "))
    people = int(input("Enter number of people: "))

    if people <= 0:
        print("Number of people must be greater than 0.")
    else:
        split = total_bill / people
        print(f"Each person should pay: ₹{round(split, 2)}")

except:
    print("Invalid input! Please enter numbers only.")
