#!/usr/bin/env python3
from utils import estimate_price, load_data, load_model

def calculate_precision():
    mileages, prices = load_data()
    theta0, theta1 = load_model()

    # Check if model is trained
    is_trained = not (theta0 == 0 and theta1 == 0)
    if not is_trained:
        print("Error: Model has not been trained yet.")
        return

    len_data = len(mileages)

    # Calculate predictions and errors
    predictions = [estimate_price(m, theta0, theta1) for m in mileages]
    errors = [predictions[i] - prices[i] for i in range(len_data)]
    squared_errors = [e ** 2 for e in errors]
    absolute_errors = [abs(e) for e in errors]

    # Calculate mean of actual prices (for R² calculation)
    mean_price = sum(prices) / len_data
    total_variance = sum((p - mean_price) ** 2 for p in prices)

    # Calculate metrics
    mse = sum(squared_errors) / len_data
    rmse = mse ** 0.5
    mae = sum(absolute_errors) / len_data
    r_squared = 1 - (sum(squared_errors) / total_variance) if total_variance != 0 else 0

    # Display results
    print("=" * 50)
    print("Model Precision Metrics")
    print("=" * 50)
    print(f"R² (Coefficient of Determination): {r_squared:.6f}")
    print(f"  → {r_squared * 100:.2f}% of variance explained")
    print(f"\nMSE (Mean Squared Error):          {mse:.2f}")
    print(f"RMSE (Root Mean Squared Error):    {rmse:.2f}")
    print(f"MAE (Mean Absolute Error):         {mae:.2f}")
    print("=" * 50)
    print(f"\nModel parameters:")
    print(f"  θ0 = {theta0:.6f}")
    print(f"  θ1 = {theta1:.6f}")
    print(f"\nDataset size: {len_data} samples")
    print("=" * 50)

    # Interpretation
    print("\nInterpretation:")
    if r_squared >= 0.9:
        print("  ✓ Excellent fit (R² ≥ 0.9)")
    elif r_squared >= 0.7:
        print("  ✓ Good fit (R² ≥ 0.7)")
    elif r_squared >= 0.5:
        print("  ~ Moderate fit (R² ≥ 0.5)")
    else:
        print("  ✗ Poor fit (R² < 0.5)")

    print(f"  Average prediction error: ±{mae:.2f}")

if __name__ == '__main__':
    calculate_precision()