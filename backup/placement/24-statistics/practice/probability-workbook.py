"""
Statistics Practice: Probability & Bayes Theorem
Core probability concepts used in AI/ML interviews.
"""
import math


def bayes_theorem(prior: float, likelihood: float, evidence: float) -> float:
    """P(A|B) = P(B|A) * P(A) / P(B)"""
    return (likelihood * prior) / evidence if evidence > 0 else 0


def conditional_probability(p_a_and_b: float, p_b: float) -> float:
    """P(A|B) = P(A and B) / P(B)"""
    return p_a_and_b / p_b if p_b > 0 else 0


def mean(data: list[float]) -> float:
    return sum(data) / len(data)


def variance(data: list[float]) -> float:
    m = mean(data)
    return sum((x - m) ** 2 for x in data) / len(data)


def std_dev(data: list[float]) -> float:
    return math.sqrt(variance(data))


def z_score_value(x: float, data_mean: float, data_std: float) -> float:
    """Calculate z-score for a value."""
    return (x - data_mean) / data_std if data_std > 0 else 0


def confidence_interval_95(data: list[float]) -> tuple[float, float]:
    """95% CI using z=1.96."""
    m = mean(data)
    se = std_dev(data) / math.sqrt(len(data))
    return (m - 1.96 * se, m + 1.96 * se)


def correlation(x: list[float], y: list[float]) -> float:
    """Pearson correlation coefficient."""
    n = len(x)
    mx, my = mean(x), mean(y)
    num = sum((xi - mx) * (yi - my) for xi, yi in zip(x, y))
    den_x = math.sqrt(sum((xi - mx) ** 2 for xi in x))
    den_y = math.sqrt(sum((yi - my) ** 2 for yi in y))
    return num / (den_x * den_y) if den_x * den_y > 0 else 0


if __name__ == "__main__":
    print("=== Bayes Theorem ===")
    # Disease test: 1% have disease, test is 99% accurate, 5% false positive
    prior = 0.01
    sensitivity = 0.99  # P(positive|disease)
    false_positive = 0.05  # P(positive|no disease)
    p_positive = sensitivity * prior + false_positive * (1 - prior)
    posterior = bayes_theorem(prior, sensitivity, p_positive)
    print(f"P(disease|positive) = {posterior:.4f} = {posterior:.1%}")
    print()

    print("=== Descriptive Statistics ===")
    data = [23, 45, 12, 67, 34, 89, 21, 56, 78, 43]
    print(f"Data: {data}")
    print(f"Mean:     {mean(data):.2f}")
    print(f"Variance: {variance(data):.2f}")
    print(f"Std Dev:  {std_dev(data):.2f}")
    print(f"Z-score of 67: {z_score_value(67, mean(data), std_dev(data)):.2f}")
    ci = confidence_interval_95(data)
    print(f"95% CI: ({ci[0]:.2f}, {ci[1]:.2f})")
    print()

    print("=== Correlation ===")
    x = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    y = [2, 4, 5, 4, 5, 7, 8, 9, 10, 12]
    r = correlation(x, y)
    print(f"X: {x}")
    print(f"Y: {y}")
    print(f"Correlation: {r:.4f}")
    print(f"Interpretation: {'Strong positive' if r > 0.7 else 'Moderate' if r > 0.4 else 'Weak'}")
