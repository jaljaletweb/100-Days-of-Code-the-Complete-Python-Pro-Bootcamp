print("Welcome to the tip calculator!")

bill = float(input("What was the total bill? $"))
tip = int(input("How much tip would you like to give? 10, 12 or 15? "))
people = int(input("How many people to split the bill? "))

total_bill = bill + (bill / 100 * tip)
person_pay = round(total_bill / people, 2)

print(f"Each person should pay: ${person_pay}")
