def scalar_expression_partials(a: float, b: float, c: float, h: float) -> tuple[float, float, float, float]:
    """
    Returns the expression value and numerical partials for a, b, and c.
    """
    fv = a*b + c
    partial1 = ((a+h)*b + c - (a*b + c))/h
    partial2 = (a*(b+h) + c - (a*b + c))/h
    partial3 = (a*b + c + h - (a*b + c))/h
    return (fv, partial1, partial2, partial3)
