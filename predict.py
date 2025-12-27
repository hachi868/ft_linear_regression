#!/usr/bin/env python3
from utils import estimate_price
import json
import os

def load_model(model_path='models/model.json'):
    if not os.path.exists(model_path):
        return 0.0, 0.0
    with open(model_path, 'r') as f:
        model = json.load(f)
    return model['theta0'], model['theta1']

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
