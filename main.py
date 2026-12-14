# Electricity price levels (in the order of consumption thresholds)
price_levels = [1901, 2289, 2894, 3456, 3844]
# price_levels = [1984, 2050, 2380, 2998, 3350, 3460]
# price_levels = [1806, 1866, 2167, 2729, 3050, 3151]
thresholds = [
    100,
    100,
    200,
    300,
    float("inf"),
]  # Total kWh thresholds for each price level

# Calculate total price levels
total_price_levels = [0, 0, 0, 0, 0]

for i in range(len(price_levels) - 1):
    if i == 0:
        total_price_levels[i] = price_levels[i] * thresholds[i]
    else:
        total_price_levels[i] = (
            price_levels[i] * thresholds[i] + total_price_levels[i - 1]
        )

print("Total price levels:", total_price_levels)


def calculate_total_consumption_from_payment(total_payment, total_price_levels):
    """Calculate the total consumption in kWh from a given payment using price levels."""
    consumption = 0
    remaining_payment = total_payment // 1.08  # Remvove the VAT

    # Go through each level to calculate the corresponding consumption
    if remaining_payment >= total_price_levels[3]:
        consumption = (
            700 + (remaining_payment - total_price_levels[3]) / price_levels[4]
        )
    elif remaining_payment >= total_price_levels[2]:
        consumption = (
            300 + (remaining_payment - total_price_levels[2]) / price_levels[3]
        )
    elif remaining_payment >= total_price_levels[1]:
        consumption = (
            200 + (remaining_payment - total_price_levels[1]) / price_levels[2]
        )
    elif remaining_payment >= total_price_levels[0]:
        consumption = 100 + (remaining_payment - total_price_levels[0]) / price_levels[1]

    return consumption


def calculate_payment_from_consumption(total_consumption, total_price_levels, divided):
    """Calculate the total payment based on consumption and price levels."""
    remaining_consumption = total_consumption
    total_payment = 0

    # Go through each level to calculate the cost for each unit consumed in that level
    for i, level_price in enumerate(price_levels):
        if (remaining_consumption - thresholds[i] / divided) >= 0:
            level_payment = total_price_levels[i] / divided
            total_payment = level_payment
            remaining_consumption -= thresholds[i] / divided
        else:
            level_payment = (
                remaining_consumption * price_levels[i]
            )  # Max units at current price level
            total_payment += level_payment
            break

    return int(total_payment * 1.08)  # Add VAT


# Get input from the user
choice = int(input("Enter 1 for total payment or 0 for total consumption: "))
if choice == 1:
    total_payment = int(input("Enter the total payment: "))
    total_consumption = calculate_total_consumption_from_payment(
        total_payment, total_price_levels
    )
else:
    total_consumption = int(input("Enter the total consumption in kWh: "))
    total_payment = calculate_payment_from_consumption(
        total_consumption, total_price_levels, 1
    )

# Enter second floor consumption and calculate first floor consumption
second_floor_consumption = int(
    input("Enter the electricity consumption of the second floor in kWh: ")
)
first_floor_consumption = total_consumption - second_floor_consumption

if first_floor_consumption > second_floor_consumption:
    second_floor_payment = calculate_payment_from_consumption(
        second_floor_consumption, total_price_levels, 2
    )
    first_floor_payment = total_payment - second_floor_payment
else:
    first_floor_payment = calculate_payment_from_consumption(
        first_floor_consumption, total_price_levels, 2
    )
    second_floor_payment = total_payment - first_floor_payment

# Display the results
print("\nResults:")
print(f"Total consumption: {total_consumption} kWh")
print(f"Total payment: {total_payment} VND")
print(f"First floor consumption: {first_floor_consumption} kWh")
print(f"Second floor consumption: {second_floor_consumption} kWh")
print(f"First floor payment: {first_floor_payment} VND")
print(f"Second floor payment: {second_floor_payment} VND")
