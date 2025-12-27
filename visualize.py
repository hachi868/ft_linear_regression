#!/usr/bin/env python3
import matplotlib.pyplot as plt
from utils import estimate_price, load_data, load_model

def visualize():
    mileages, prices = load_data()
    theta0, theta1 = load_model()

    # Check if model is trained
    is_trained = not (theta0 == 0 and theta1 == 0)

    if not is_trained:
        print("Model has not been trained yet.")
        print("Displaying training data only...\n")

    # Create scatter plot of training data
    plt.scatter(mileages, prices, color='blue', alpha=0.6, label='Training data')

    # Plot regression line if model is trained
    if is_trained:
        plt.title(f'Linear Regression: Price vs Mileage\nθ0={theta0:.2f}, θ1={theta1:.6f}')
        # Generate points for regression line
        min_mileage = min(mileages)
        max_mileage = max(mileages)
        x_line = [min_mileage, max_mileage]
        y_line = [estimate_price(x, theta0, theta1) for x in x_line]
        # ex: [estimate_price(22899, 8481.17, -0.021),
        #      estimate_price(240000, 8481.17, -0.021)]
        #    = [7994.06, 3378.05]
        plt.plot(x_line, y_line, color='red', linewidth=2, label='Regression line')
    else:
        plt.title('Training Data: Price vs Mileage\n(Model not trained yet)')

    # Labels and formatting
    plt.xlabel('Mileage (km)')
    plt.ylabel('Price')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()

if __name__ == '__main__':
    visualize()