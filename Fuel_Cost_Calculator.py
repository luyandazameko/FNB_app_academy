kilometers = float(input("Enter how many kilometers they want to drive: "))
price_per_liter = float(input("Enter the current price per liter of fuel: "))
liters_needed = kilometers / 10
fuel_cost = round(liters_needed * price_per_liter, 2)
print(f"The estimated fuel cost is: ${fuel_cost}")

