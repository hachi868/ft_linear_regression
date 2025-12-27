#!/usr/bin/env python3
import csv
import json
import os
from utils import estimate_price

def load_data(data_path='data/data.csv'):
    mileages = []
    prices = []

    with open(data_path, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            mileages.append(float(row['km']))
            prices.append(float(row['price']))
    return mileages, prices

def normalize(values):
    normalized_val = []
    min_val = min(values)
    max_val = max(values)
    range_val = max_val - min_val
    # Cannot normalize when range_val is 0 (all values are identical)
    if range_val == 0:
        normalized_val = [0] * len(values)
    else:
        for val in values:
            normalized_val.append((val - min_val) / range_val)
    return normalized_val, min_val, max_val

def train_model(mileages, prices, learning_rate=0.1, iterations=1000):
    # 1. データを正規化
    norm_mileages, min_mileage, max_mileage = normalize(mileages)
    norm_prices, min_price, max_price = normalize(prices)

    len_data = len(mileages)

    # Initialize theta
    theta0 = 0.0
    theta1 = 0.0

    # Gradient descent loop
    for iteration in range(iterations):
        tmp_theta0 = 0.0
        tmp_theta1 = 0.0

        # Accumulate errors across all data points
        for i in range(len_data):
            diff = estimate_price(norm_mileages[i], theta0, theta1) - norm_prices[i]
            tmp_theta0 += diff
            tmp_theta1 += diff * norm_mileages[i]

        # Calculate average and apply learning rate
        tmp_theta0 *= learning_rate * (1 / len_data)
        tmp_theta1 *= learning_rate * (1 / len_data)
        # Simultaneous update
        theta0 -= tmp_theta0
        theta1 -= tmp_theta1

        # if iteration % 100 == 0:
        #     print(f"Iteration {iteration}/{iterations}")

    # Denormalize to original scale
    range_mileage = max_mileage - min_mileage
    range_price = max_price - min_price
    if range_mileage == 0:
        return min_price, 0.0
    final_theta1 = theta1 * range_price / range_mileage
    final_theta0 = min_price + range_price * (theta0 - theta1 * min_mileage / range_mileage)
    return final_theta0, final_theta1

def save_model(theta0, theta1, model_path='models/model.json'):
     os.makedirs('models', exist_ok=True)

     model = {
         'theta0': theta0,
         'theta1': theta1
     }
     with open(model_path, 'w') as f:
         json.dump(model, f)

def main():
    print("Training model...")
    mileages, prices = load_data()
    theta0, theta1 = train_model(mileages, prices)
    save_model(theta0, theta1)
    print(f"Complete! theta0={theta0:.2f}, theta1={theta1:.6f}")  # 最終結果

if __name__ == '__main__':
    main()
