"""
Statistics Practice: Hypothesis Testing & A/B Test Simulation
Simulate A/B tests and calculate statistical significance.
"""
import random
import math


def normal_cdf(x: float) -> float:
    """Approximate CDF of standard normal distribution."""
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def z_score(p1: float, p2: float, n1: int, n2: int) -> float:
    """Calculate z-score for two proportions."""
    p_pool = (p1 * n1 + p2 * n2) / (n1 + n2)
    se = math.sqrt(p_pool * (1 - p_pool) * (1/n1 + 1/n2))
    return (p2 - p1) / se if se > 0 else 0


def p_value(z: float) -> float:
    """Two-tailed p-value from z-score."""
    return 2 * (1 - normal_cdf(abs(z)))


def simulate_ab_test(
    base_rate: float,
    lift: float,
    sample_size: int = 10000,
    alpha: float = 0.05
) -> dict:
    """Simulate an A/B test and return results."""
    control_conversions = sum(random.random() < base_rate for _ in range(sample_size))
    treatment_conversions = sum(random.random() < (base_rate * (1 + lift)) for _ in range(sample_size))

    p_control = control_conversions / sample_size
    p_treatment = treatment_conversions / sample_size

    z = z_score(p_control, p_treatment, sample_size, sample_size)
    p = p_value(z)
    significant = p < alpha

    return {
        "control_rate": round(p_control, 4),
        "treatment_rate": round(p_treatment, 4),
        "lift_observed": round((p_treatment - p_control) / p_control * 100, 2) if p_control > 0 else 0,
        "z_score": round(z, 3),
        "p_value": round(p, 4),
        "significant": significant,
        "alpha": alpha,
        "sample_size": sample_size,
    }


def required_sample_size(
    baseline_rate: float,
    mde: float,
    alpha: float = 0.05,
    power: float = 0.80
) -> int:
    """Calculate required sample size per variant."""
    z_alpha = 1.96  # for alpha = 0.05 two-tailed
    z_beta = 0.84   # for power = 0.80

    p1 = baseline_rate
    p2 = baseline_rate * (1 + mde)
    numerator = (z_alpha + z_beta) ** 2 * (p1 * (1 - p1) + p2 * (1 - p2))
    denominator = (p2 - p1) ** 2

    return math.ceil(numerator / denominator) if denominator > 0 else 0


if __name__ == "__main__":
    print("=== A/B Test Simulation ===\n")

    # Scenario: Base conversion 10%, expecting 5% lift
    result = simulate_ab_test(base_rate=0.10, lift=0.05, sample_size=10000)
    print(f"Control rate:    {result['control_rate']:.2%}")
    print(f"Treatment rate:  {result['treatment_rate']:.2%}")
    print(f"Observed lift:   {result['lift_observed']:.1f}%")
    print(f"Z-score:         {result['z_score']}")
    print(f"P-value:         {result['p_value']}")
    print(f"Significant:     {result['significant']}")
    print()

    # Sample size calculation
    n = required_sample_size(baseline_rate=0.10, mde=0.05)
    print(f"=== Sample Size Calculator ===")
    print(f"Baseline: 10%, MDE: 5% lift")
    print(f"Required: {n} samples per variant")
    print()

    # Multiple simulations
    print("=== 10 Simulations ===")
    significant_count = 0
    for i in range(10):
        r = simulate_ab_test(base_rate=0.10, lift=0.05, sample_size=5000)
        if r["significant"]:
            significant_count += 1
        print(f"  Run {i+1}: lift={r['lift_observed']:.1f}%, p={r['p_value']:.4f}, sig={r['significant']}")
    print(f"\nSignificant: {significant_count}/10")
