import math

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
