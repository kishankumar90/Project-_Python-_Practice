# Electricity bill calculator

units = float(input("Enter electricity units: "))
fixed_charge = 50

if units < 0:
    print("Invalid input! Units cannot be negative.")
else:
    if units <= 100:
        bill = units * 5
    elif units <= 200:
        bill = (100 * 5) + (units - 100) * 7
    else:
        bill = (100 * 5) + (100 * 7) + (units - 200) * 10

    total_bill = bill + fixed_charge
   
    print("Electricity Units:", units)
    print("Energy Charge:", bill)
    print("Fixed Charge:", fixed_charge)
    print("Total Electricity Bill:", total_bill)
