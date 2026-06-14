destination = input("Where are you going? ")
total_distance = float(input("How many miles will you be traveling in total? "))
fuel_efficiency = float(input("What is your vehicle's miles per gallon? "))
gas_price = float(input("What is the current price of gas per gallon? ")) 
nights_spent = int(input("How many nights will you be staying? "))
hotel_cost_per_night = float(input("What is the cost of the hotel per night? "))
daily_food_cost = float(input("What is your estimated daily food cost? "))

gallons_needed = total_distance / fuel_efficiency
total_gas_cost = gallons_needed * gas_price
total_hotel_cost = nights_spent * hotel_cost_per_night
total_food_cost = (nights_spent + 1) * daily_food_cost
grand_total = total_gas_cost + total_hotel_cost + total_food_cost

print("==== Road Trip Budget Breakdown Summary ====")


print(f"Destination: {destination}")
print(f"Total distance: {total_distance} miles")

print("==== Cost Breakdown: ====")

print(f"Gas: ({gallons_needed:.2f} gallons at ${gas_price:.2f}/gallon) = ${total_gas_cost:.2f}")

print(f"Hotel: {nights_spent} nights at ${hotel_cost_per_night:.2f}/night) = ${total_hotel_cost:.2f}")

print(f"Food: {(nights_spent + 1)} days at ${daily_food_cost:.2f}/day) = ${total_food_cost:.2f}")

print("=" * 40)

print(f"Grand total: ${grand_total:.2f}")

