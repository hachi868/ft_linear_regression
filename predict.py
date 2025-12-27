#!/usr/bin/env python3
from utils import estimate_price, load_model

def display_result(price):
    if price < 0:
        print(f"[Warning] Estimated price is negative: {price:.2f}")
        print("This suggests the mileage is outside the training data range.")
        print(f"Displaying as: 0.00 (no value)")
        return
    print(f"Estimated price: {price:.2f}")

def main():
    theta0, theta1 = load_model()

    if theta0 == 0 and theta1 == 0:
        print(f"Model has not been trained yet.")
        return

    try:
        mileage = float(input("Enter the mileage (km): "))
    except ValueError:
        print(f"Error: Please enter a valid number for mileage.")
        return

    try:
        display_result(estimate_price(mileage, theta0, theta1))
    except (ValueError, TypeError) as e:
        print(f"Error: {e}")

if __name__ == '__main__':
    main()
