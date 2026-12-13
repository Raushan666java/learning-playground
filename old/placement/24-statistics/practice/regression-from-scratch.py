"""
Statistics Practice: Linear Regression from Scratch
Implement OLS regression using only Python math library.
"""


def mean(data: list[float]) -> float:
    return sum(data) / len(data)


def linear_regression(x: list[float], y: list[float]) -> dict:
    """Simple linear regression: y = mx + b"""
    n = len(x)
    mx, my = mean(x), mean(y)

    num = sum((xi - mx) * (yi - my) for xi, yi in zip(x, y))
    den = sum((xi - mx) ** 2 for xi in x)

    slope = num / den if den > 0 else 0
    intercept = my - slope * mx

    # R-squared
    y_pred = [slope * xi + intercept for xi in x]
    ss_res = sum((yi - yp) ** 2 for yi, yp in zip(y, y_pred))
    ss_tot = sum((yi - my) ** 2 for yi in y)
    r_squared = 1 - (ss_res / ss_tot) if ss_tot > 0 else 0

    return {
        "slope": round(slope, 4),
        "intercept": round(intercept, 4),
        "r_squared": round(r_squared, 4),
        "equation": f"y = {slope:.4f}x + {intercept:.4f}",
    }


def multiple_regression(X: list[list[float]], y: list[float]) -> dict:
    """Multiple regression using normal equation: beta = (X'X)^-1 X'y"""
    n = len(X)
    p = len(X[0])

    # Add intercept column
    X_aug = [[1] + row for row in X]

    # Transpose
    Xt = list(zip(*X_aug))

    # XtX
    XtX = [[sum(a * b for a, b in zip(row_i, col_j)) for col_j in zip(*X_aug)] for row_i in Xt]

    # Xty
    Xty = [sum(a * b for a, b in zip(row, y)) for row in Xt]

    # Solve using Gaussian elimination (simple version)
    beta = solve_linear_system(XtX, Xty)

    return {
        "coefficients": [round(b, 4) for b in beta],
        "intercept": round(beta[0], 4),
    }


def solve_linear_system(A: list[list[float]], b: list[float]) -> list[float]:
    """Solve Ax = b using Gaussian elimination with partial pivoting."""
    n = len(A)
    M = [row[:] + [bi] for row, bi in zip(A, b)]

    for col in range(n):
        max_row = max(range(col, n), key=lambda r: abs(M[r][col]))
        M[col], M[max_row] = M[max_row], M[col]

        for row in range(col + 1, n):
            factor = M[row][col] / M[col][col] if M[col][col] != 0 else 0
            for j in range(col, n + 1):
                M[row][j] -= factor * M[col][j]

    x = [0] * n
    for i in range(n - 1, -1, -1):
        x[i] = (M[i][n] - sum(M[i][j] * x[j] for j in range(i + 1, n))) / M[i][i]
    return x


if __name__ == "__main__":
    print("=== Simple Linear Regression ===")
    x = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    y = [2.1, 4.2, 5.8, 8.3, 10.1, 11.9, 14.2, 15.8, 18.1, 20.2]

    result = linear_regression(x, y)
    print(f"X: {x}")
    print(f"Y: {y}")
    print(f"Equation: {result['equation']}")
    print(f"R-squared: {result['r_squared']}")
    print(f"Slope: {result['slope']} (each +1 x adds {result['slope']:.2f} to y)")
    print()

    # Predict
    x_new = 11
    y_pred = result["slope"] * x_new + result["intercept"]
    print(f"Prediction for x={x_new}: y={y_pred:.2f}")
    print()

    print("=== Multiple Regression ===")
    # Predict house price from size and bedrooms
    X = [
        [1400, 3], [1600, 3], [1700, 3], [1875, 3],
        [1100, 2], [1550, 2], [2350, 4], [2450, 4],
    ]
    y = [245000, 312000, 279000, 308000, 199000, 219000, 405000, 324000]

    result = multiple_regression(X, y)
    print(f"Coefficients: {result['coefficients']}")
    print(f"Intercept: {result['intercept']}")
    print(f"Equation: price = {result['coefficients'][1]}*size + {result['coefficients'][2]}*bedrooms + {result['intercept']}")
