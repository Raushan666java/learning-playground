# A/B Testing & Statistics Interview Q&A

> 10 questions with detailed answers for AI-ML/Data Science interviews.

---

## Q1: What is A/B testing and when do you use it?

A/B testing compares two versions to determine which performs better. Users are randomly split: control (A) sees original, treatment (B) sees new version.

**Use when:** Making product decisions (button color, algorithm change, pricing). Need statistical evidence, not opinion.

**Don't use when:** Already have a clear winner, extremely low traffic (use Bayesian instead), ethical concerns (randomizing healthcare), or change is too small to measure.

---

## Q2: What is statistical significance and p-value?

**P-value:** Probability of observing results at least as extreme if the null hypothesis is true (no difference).

**Statistical significance:** p-value < alpha (typically 0.05). Means observed difference is unlikely due to chance.

**Common misconception:** p=0.04 does NOT mean 96% confident B is better. It means: if there were truly no difference, there's a 4% chance of seeing this result.

**Practical significance:** p=0.04 with 0.1% improvement is statistically significant but practically useless. Always check effect size.

---

## Q3: How do you calculate sample size?

Formula for comparing two proportions:

```
n = (Z_alpha/2 + Z_beta)^2 * (p1*(1-p1) + p2*(1-p2)) / (p2 - p1)^2
```

**Key inputs:**
- **Baseline conversion rate** (p1): existing rate
- **Minimum detectable effect** (MDE): smallest improvement worth detecting
- **Significance level** (alpha): typically 0.05
- **Power** (1-beta): typically 0.80

**Example:** Baseline 10%, want to detect 2% lift, alpha=0.05, power=0.80:
~3,800 samples per variant.

**Quick rule:** Smaller effects need larger samples. Higher power needs larger samples.

---

## Q4: What is multiple testing and how do you correct for it?

When running many tests, some will appear significant by chance (false positives).

**Bonferroni correction:** alpha_adj = alpha / n_tests. Very conservative.

**Benjamini-Hochberg (FDR):** Controls false discovery rate. Less conservative, preferred for many comparisons.

**Example:** Testing 100 features at alpha=0.05. Without correction: ~5 false positives expected. With Bonferroni: alpha becomes 0.0005.

---

## Q5: Explain the difference between one-tailed and two-tailed tests.

**One-tailed:** Tests if B is better than A (directional). More power, but can't detect if B is worse.

**Two-tailed:** Tests if B is different from A (either direction). Default in most A/B tests.

**When to use one-tailed:** You're sure the change can only go one way (e.g., adding a feature can't hurt). Rarely used in practice.

---

## Q6: What is a confidence interval and how do you interpret it?

95% CI = [1.2%, 3.4%] for conversion rate improvement.

**Interpretation:** If we repeated the experiment 100 times, ~95 of the intervals would contain the true effect. NOT: 95% chance the true effect is in this interval.

**Practical use:** If CI includes 0 (e.g., [-0.5%, 2.1%]), the result is not significant. If entire CI is above 0, significant improvement.

---

## Q7: What are the assumptions of a t-test?

1. **Independence:** Observations are independent
2. **Normality:** Data is approximately normal (or large sample size, n>30)
3. **Equal variance:** Variances are similar between groups (Welch's t-test relaxes this)

**Violation impact:** With large samples, t-test is robust to normality violation (CLT). With small samples, use Mann-Whitney U test instead.

---

## Q8: Explain Bayesian A/B testing vs frequentist.

**Frequentist:** Fixed sample size, p-value, reject/fail to reject null. Can't peek at results.

**Bayesian:** Calculates probability of each variant being best. Can peek anytime, stop early.

```python
# Bayesian approach (simplified)
from scipy import stats

# Prior: Beta(1, 1) = uniform
# After data: Beta(successes + 1, failures + 1)
alpha_a, beta_a = successes_a + 1, failures_a + 1
alpha_b, beta_b = successes_b + 1, failures_b + 1

# Probability B > A via Monte Carlo
samples_a = np.random.beta(alpha_a, beta_a, 100000)
samples_b = np.random.beta(alpha_b, beta_b, 100000)
prob_b_better = (samples_b > samples_a).mean()  # e.g., 0.97 = 97% B is better
```

**When to use Bayesian:** Want to stop early, want probability of being best, small sample sizes.

---

## Q9: What is CUPED and how does it reduce variance?

CUPED (Controlled-experiment Using Pre-Experiment Data) uses pre-experiment metrics to reduce variance.

```python
import numpy as np

def cuped_adjustment(y_post, y_pre):
    """CUPED adjustment using pre-experiment data."""
    cov = np.cov(y_post, y_pre)[0, 1]
    var = np.var(y_pre)
    theta = cov / var
    return y_post - theta * (y_pre - y_pre.mean())
```

**Why it works:** If pre-experiment behavior predicts post-experiment behavior, subtracting that component reduces noise. Can reduce variance by 20-50%, meaning fewer samples needed.

---

## Q10: Common pitfalls in A/B testing.

1. **Peeking problem:** Checking results early inflates false positive rate. Use sequential testing.
2. **Simpson's paradox:** Overall result differs from subgroup results. Check segments.
3. **Novelty effect:** Users like new features initially, then revert. Run longer tests.
4. **Selection bias:** Non-random assignment. Check randomization.
5. **Multiple comparisons:** Testing many variants without correction. Use Bonferroni/FDR.
6. **Underpowered tests:** Too small sample. Calculate power before starting.
7. **Duration bias:** Test during unusual periods (holidays). Include full week cycles.
8. **Ignoring interaction effects:** Running multiple tests simultaneously can interact.
