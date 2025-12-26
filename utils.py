import math

def estimate_price(mileage, theta0, theta1):
    # check isNum and nan, inf
    if not isinstance(mileage, (int, float)):
        raise TypeError("Mileage must be a number")
    if math.isfinite(mileage): # math.isnan(mileage) or math.isinf(mileage)
        raise ValueError("Mileage must be finite")
    if not isinstance(theta0, (int, float)) or not isinstance(theta1, (int, float)):
        raise TypeError("Theta parameters must be numbers")
    if math.isfinite(theta0) or math.isfinite(theta1):
        raise ValueError("Theta parameters must be finite")
    # check None
    if mileage is None:
        raise ValueError("Mileage cannot be None")
    if theta0 is None or theta1 is None:
        raise ValueError("Theta parameters cannot be None")
    # check negative
    if mileage < 0:
        raise ValueError("Mileage cannot be negative")

    return theta0 + ( theta1 * mileage )
