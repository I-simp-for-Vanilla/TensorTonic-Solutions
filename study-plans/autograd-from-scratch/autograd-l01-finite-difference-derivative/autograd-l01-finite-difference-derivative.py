import numpy as np

def finite_difference_derivative(coefficients: list, x: float, h: float) -> tuple[float, float, float]:
    """
    Returns the value at x, the value at x plus h, and the estimated slope.
    """
    f_x = 0
    f_xh = 0
    for i in range(len(coefficients)):
        f_x += coefficients[i]* (x**i)
        f_xh += coefficients[i]* ((x+h)**i)
    slop = (f_xh - f_x) / h
    return (f_x, f_xh, slop)
