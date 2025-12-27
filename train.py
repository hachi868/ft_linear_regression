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
    """Normalize values to [0, 1] range."""
    # TODO(human): 正規化を実装
    # min, max を計算して、(value - min) / (max - min) で正規化
    # 戻り値: (normalized_values, min_value, max_value)
    pass

def train_model(mileages, prices, learning_rate=0.1, iterations=1000):
    """Train linear regression model using gradient descent."""
    # TODO(human): 勾配降下法を実装
    # 1. データを正規化
    # 2. theta0=0, theta1=0 から開始
    # 3. iterations 回ループして更新
    # 4. 元のスケールに戻す
    pass

def save_model(theta0, theta1, model_path='models/model.json'):
     os.makedirs('models', exist_ok=True)

     model = {
         'theta0': theta0,
         'theta1': theta1
     }
     with open(model_path, 'w') as f:
         json.dump(model, f)

def main():
    """Main training function."""
    # TODO(human): 全体の流れを実装
    pass

if __name__ == '__main__':
    main()
