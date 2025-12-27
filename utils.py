import math
import csv
import json
import os

def estimate_price(mileage, theta0, theta1):
    # check isNum
    if not isinstance(mileage, (int, float)):
        raise TypeError("Mileage must be a number")
    if not isinstance(theta0, (int, float)) or not isinstance(theta1, (int, float)):
        raise TypeError("Theta parameters must be numbers")
    # check finite(not nan, inf, None)
    if not math.isfinite(mileage): # math.isnan(mileage) or math.isinf(mileage)
        raise ValueError("Mileage must be finite")
    if not math.isfinite(theta0) or not math.isfinite(theta1):
        raise ValueError("Theta parameters must be finite")
    # check negative
    if mileage < 0:
        raise ValueError("Mileage cannot be negative")

    return theta0 + ( theta1 * mileage )

def load_data(data_path='data/data.csv'):
    """Load training data from CSV file."""
    mileages = []
    prices = []

    with open(data_path, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            mileages.append(float(row['km']))
            prices.append(float(row['price']))
    return mileages, prices

def load_model(model_path='models/model.json'):
    """Load trained model parameters from JSON file."""
    if not os.path.exists(model_path):
        return 0.0, 0.0
    with open(model_path, 'r') as f:
        model = json.load(f)
    return model['theta0'], model['theta1']
