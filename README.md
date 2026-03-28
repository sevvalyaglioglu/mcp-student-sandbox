# README for mystery_module.py

## Overview
The `mystery_module.py` file contains a Python function `fn_x` that solves quadratic equations of the form:

```
ax^2 + bx + c = 0
```

This function calculates the roots of the quadratic equation using the quadratic formula:

```
x = (-b ± √(b^2 - 4ac)) / 2a
```

## Function Details

### `fn_x(a, b, c)`

#### Parameters:
- `a` (float): The coefficient of the quadratic term (x^2). Must not be zero.
- `b` (float): The coefficient of the linear term (x).
- `c` (float): The constant term.

#### Returns:
- A tuple of two floats representing the roots of the quadratic equation if real roots exist.
- `None` if the discriminant (`b^2 - 4ac`) is negative, indicating no real roots.

#### Formula:
The function uses the quadratic formula to compute the roots:

```
x1 = (-b + √(b^2 - 4ac)) / 2a
x2 = (-b - √(b^2 - 4ac)) / 2a
```

## Usage Example

```python
from mystery_module import fn_x

# Coefficients for the quadratic equation: x^2 - 3x + 2 = 0
a = 1
b = -3
c = 2

roots = fn_x(a, b, c)
if roots:
    print(f"The roots of the equation are: {roots[0]} and {roots[1]}")
else:
    print("No real roots exist.")
```

## Notes
- Ensure that `a` is not zero, as this would make the equation linear, not quadratic.
- The function does not handle complex roots; it returns `None` if the discriminant is negative.