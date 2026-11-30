# Road Trip Planner

A simple Python command-line program that estimates the total cost of a road trip. It asks for a few details about your trip, then prints a budget breakdown for gas, hotel, and food.

## Features

- Calculates gallons of gas needed and total fuel cost
- Calculates total hotel cost based on number of nights
- Estimates food cost for each day of the trip (nights + 1)
- Prints a clean, formatted summary with a grand total

## Requirements

- Python 3.6 or newer (uses f-strings)
- No external libraries needed

## How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/Lena6779/Road_Trip_Planner.git
   cd Road_Trip_Planner
   ```
2. Run the script:
   ```bash
   python Road_Trip_Planner.py
   ```
3. Answer the prompts in the terminal.

## Inputs

| Prompt | Example |
|---|---|
| Destination | Savannah |
| Total miles | 300 |
| Vehicle miles per gallon | 25 |
| Gas price per gallon | 3.10 |
| Number of nights | 2 |
| Hotel cost per night | 120 |
| Daily food cost | 40 |

## Example Output

```
==== Road Trip Budget Breakdown Summary ====
Destination: Savannah
Total distance: 300.0 miles
==== Cost Breakdown: ====
Gas: (12.00 gallons at $3.10/gallon) = $37.20
Hotel: (2 nights at $120.00/night) = $240.00
Food: (3 days at $40.00/day) = $120.00
========================================
Grand total: $397.20
```

## How the Math Works

- **Gallons needed** = total miles ÷ miles per gallon
- **Gas cost** = gallons needed × gas price
- **Hotel cost** = nights × hotel cost per night
- **Food cost** = (nights + 1) × daily food cost
- **Grand total** = gas + hotel + food

## Concepts Practiced

- Getting user input with `input()`
- Converting types with `float()` and `int()`
- Arithmetic operations and order of operations
- Formatting output with f-strings and `:.2f`

## Author

Lena Hersloff
