# A/B Testing & Statistics Interview Q&A

> 25 questions with detailed answers for AI-ML/Data Science interviews, plus a worked example,
> common mistakes, and a quiz.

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

---

## Q11: What is an experiment in the scientific sense, and what makes an A/B test valid?

An experiment is a controlled comparison where you manipulate exactly one variable (the treatment) while holding everything else constant, then measure the outcome. A/B testing is just this applied to software products.

Three pillars of a valid experiment:
1. **Randomization** - users are assigned to control/treatment by a random process, not by choice or observable attribute.
2. **Control** - the control group receives the status quo. Nothing changes for them.
3. **Measurement** - you measure the same metric in the same way for both groups.

If any pillar is broken, you do not have an experiment -- you have an observational study, which is subject to confounding. For example, if you show the new checkout to "power users" and the old one to everyone else, any difference in conversion could be due to user type, not the checkout redesign.

---

## Q12: Explain randomization and SUTVA.

**Randomization** means each user independently has a fixed probability (usually 50/50) of being assigned to treatment. This ensures the only systematic difference between groups is the treatment itself.

**SUTVA (Stable Unit Treatment Value Assumption)** has two parts:
1. **No interference:** One user's treatment does not affect another user's outcome. This fails in social networks (if my friend sees a new feature, it affects my experience) and marketplaces (if more drivers get a surge pricing treatment, it affects passenger wait times for the control group).
2. **No hidden versions of treatment:** Every unit in the treatment group receives the same treatment. No alternative formulations.

When SUTVA is violated, you need cluster randomization (randomize groups of users who interact with each other) or interference-aware designs like graph cluster randomization.

---

## Q13: What is the difference between stratified randomization and simple randomization?

**Simple randomization:** flip a coin for each user. Over large samples, groups are roughly equal, but small samples can产生 lopsided splits.

**Stratified randomization:** first divide users into strata (e.g., country, platform, new vs returning), then randomize within each stratum. This ensures balance on known covariates.

**Why stratify:** Reduces variance (the metric within each stratum is more homogeneous) and ensures you do not accidentally over-represent a subgroup. For example, if 60% of traffic is mobile but your simple randomization gives 70% mobile to treatment, the result could be confounded by platform.

**When to use stratified:** Always, when you know important covariates. Most experimentation platforms (Google, Meta, Microsoft) stratify by geography, platform, and user tenure by default.

---

## Q14: What is Sample Ratio Mismatch (SRM) and why does it matter?

SRM means the actual split between control and treatment differs from the intended split (e.g., you planned 50/50 but got 52/48). This is detected with a chi-squared test on the observed vs expected counts.

**Why it matters:** SRM indicates something is systematically filtering users out of one group. Common causes:
- Bugs in the randomization bucketing code
- A feature flag that excludes certain users
- Users being counted multiple times
- Cache or CDN serving stale assignments

**What to do:** Never analyze results if SRM is detected. First fix the root cause. An SRM of even 1% can bias results significantly if the imbalance correlates with the metric.

---

## Q15: What are guardrail metrics?

Guardrail metrics are metrics you monitor during an experiment to make sure the treatment is not causing harm on dimensions you are not optimizing for. They are not the primary decision metric -- they are safety checks.

**Examples:**
- While testing a new recommendation algorithm (primary metric: click-through rate), guardrail metrics include: page load time, error rate, user-reported crashes, revenue per session.
- While testing a new pricing page (primary metric: sign-up rate), guardrails include: support ticket volume, refund rate, NPS.

**Rule:** If a guardrail metric degrades significantly, you stop the experiment regardless of the primary metric result. Guardrails prevent local optimization that causes global harm.

---

## Q16: What are primary, secondary, and guardrail metrics? What is an OEC?

**Primary metric:** The single metric that determines whether you ship the treatment. Must be pre-registered (decided before the experiment starts) to prevent p-hacking.

**Secondary metrics:** Additional metrics you want to understand but that do not determine the ship decision. They explain *why* the primary moved (e.g., primary is conversion rate, secondary is time-on-page and bounce rate).

**Guardrail metrics:** Safety checks (see Q15).

**OEC (Overall Evaluation Criterion):** A single composite metric that captures the overall value of the experiment, often a weighted combination. For example, for a news feed: OEC = 0.6 * engagement_rate + 0.2 * session_duration + 0.2 * shares. The OEC prevents optimizing one dimension at the expense of others.

**Interview tip:** Always ask "what is the primary metric?" at the start of any A/B testing discussion. It shows you think about experiment design, not just statistics.

---

## Q17: What is the difference between long-term and short-term metrics?

**Short-term metrics** are measured during the experiment window (e.g., 2-week test: conversion rate during those 2 weeks). They are responsive and cheap.

**Long-term metrics** measure lasting impact (e.g., 90-day retention, lifetime value). They are the ground truth but are impractical to wait for before every decision.

**The trap:** Optimizing short-term metrics can harm long-term ones. A clickbait headline boosts short-term CTR but erodes trust and reduces long-term retention. This is why companies maintain holdback experiments: a small percentage of users长期 receive no changes, and long-term metrics are tracked to calibrate whether short-term wins translate.

**Practical approach:** Use short-term metrics for day-to-day decisions, but periodically run longer-term evaluations (quarterly) to check that short-term gains are not cannibalizing long-term health.

---

## Q18: What are novelty and primacy effects?

**Novelty effect:** Users engage more with something new simply because it is new. This fades over time as users get used to it. If you measure during the novelty window, you overestimate the treatment effect.

**Primacy effect:** Users习惯 the old version, and any change causes temporary confusion or disengagement. This also fades.

**How to detect:** Plot the treatment effect over time. If the effect is large in week 1 and shrinks by week 3, that is novelty. If the effect is negative in week 1 and recovers by week 3, that is primacy.

**How to handle:** Run the experiment for at least 2 full weeks (ideally 4) to let these effects wash out. If you must ship early, monitor post-ship for effect decay.

---

## Q19: What is sequential testing (SPRT) and why is it better than peeking?

**Peeking** at results before the planned sample size and stopping when p < 0.05 inflates the false positive rate far above 5%. This is because every time you peek, you are effectively running a new test.

**Sequential testing** (specifically SPRT -- Sequential Probability Ratio Test) controls the error rate even when you peek. It works by computing a likelihood ratio at each interim analysis and comparing to pre-set boundaries.

```python
import numpy as np

def sprt_boundaries(alpha=0.05, beta=0.20):
    """Compute SPRT boundaries for a proportion test."""
    A = (1 - beta) / alpha       # upper boundary (stop, reject H0)
    B = beta / (1 - alpha)       # lower boundary (stop, fail to reject H0)
    return np.log(A), np.log(B)

def sprt_check(n_successes, n_total, p0=0.10, p1=0.12, alpha=0.05, beta=0.20):
    """Check SPRT at each observation."""
    log_A, log_B = sprt_boundaries(alpha, beta)
    n_failures = n_total - n_successes
    # Log-likelihood ratio under H1 vs H0
    llr = (n_successes * np.log(p1 / p0) +
           n_failures * np.log((1 - p1) / (1 - p0)))
    if llr >= log_A:
        return "REJECT H0 -- treatment is better"
    elif llr <= log_B:
        return "FAIL TO REJECT H0 -- no evidence of improvement"
    else:
        return "CONTINUE -- need more data"
```

**When to use:** When you want the flexibility to stop early if the effect is very large (or clearly null) without inflating error rates. Used extensively at large tech companies.

---

## Q20: What is a multi-armed bandit and when would you use it instead of A/B testing?

A multi-armed bandit adaptively allocates more traffic to the better-performing variant as data accumulates, rather than waiting for a fixed-horizon test.

**Algorithm (epsilon-greedy):** With probability epsilon, explore (random arm); with probability 1-exploit, pick the currently best arm.

```python
import numpy as np

def epsilon_greedy(rewards, epsilon=0.1):
    """Select arm using epsilon-greedy. rewards = {arm: [list of observed rewards]}."""
    if np.random.random() < epsilon:
        return np.random.choice(list(rewards.keys()))
    else:
        means = {arm: np.mean(vals) for arm, vals in rewards.items() if len(vals) > 0}
        if not means:
            return np.random.choice(list(rewards.keys()))
        return max(means, key=means.get)
```

**Tradeoff vs A/B testing:**
- Bandit minimizes regret (less traffic wasted on the worse variant) but cannot give you a clean statistical answer about whether A is better than B.
- A/B testing gives you a definitive p-value and confidence interval but wastes traffic on the losing variant.

**Use bandits when:** You do not need a rigorous statistical answer, the cost of serving the worse variant is high (e.g., showing bad ads loses revenue), or you are doing UX optimization where any improvement is welcome.

**Use A/B testing when:** You need a publishable/defensible result, you need to understand *why* something worked, or you are making a one-time product decision.

---

## Q21: When should you NOT use A/B testing?

1. **When the decision is already obvious.** If your app crashes on Android 14, fix it -- do not A/B test the fix.
2. **When sample size is too small.** If you have 500 monthly users, you cannot detect any realistic effect. Use qualitative research instead.
3. **When the metric takes too long to mature.** If you are testing a feature that impacts 12-month retention, you cannot wait a year for results.
4. **When interference violates SUTVA.** Social features, marketplace dynamics, network effects.
5. **When the treatment is risky or irreversible.** Changing pricing, deleting a feature users depend on.
6. **When you need to understand causation, not just effect size.** A/B tests tell you "B is better" but not always "why." Pair with qualitative research.
7. **When the change is too small to measure practically.** A 0.01% improvement may be statistically significant with enough data but not worth the engineering cost.

---

## Q22: How do you construct the control and treatment groups properly?

**Control:** Must be the current production experience. No changes whatsoever. If the current experience has a bug, the control has the bug too -- otherwise you are measuring the bug fix, not the feature.

**Treatment:** The new experience, deployed behind a feature flag. Must be self-contained: no partial rollouts, no "treatment only for new users."

**Common construction mistakes:**
- Control group sees a "placeholder" instead of the real product.
- Treatment is deployed to 100% then compared to historical data (before/after is not A/B testing).
- Feature flag has different behavior across browsers or platforms.
- Treatment includes multiple changes that cannot be separated.

**Instrumentation:** Both groups must have identical tracking. If the treatment group has an extra analytics event that the control does not, you may be measuring tracking overhead, not the feature.

**One user, one vote:** Each user must be consistently assigned to one group for the duration of the experiment. Bucketing should be deterministic based on a hash of user_id (not random on each page load).

---

## Q23: What are time effects and how do you handle them?

**Day-of-week effect:** Conversion rates differ by day (weekends vs weekdays). If your experiment runs Monday-Wednesday for treatment but Thursday-Saturday for control, the comparison is confounded by day effects.

**Holiday effects:** Running an experiment during Black Friday gives you Black Friday behavior, not normal behavior.

**How to handle:**
1. Always run experiments for complete weeks (multiples of 7 days).
2. Start and stop experiments at the same time for both groups.
3. If you must start mid-week, account for it in your analysis (stratify by day).
4. Avoid launching during major holidays or events unless that is specifically what you are testing.

---

## Q24: Explain the delta method and why it matters for ratio metrics.

Many important metrics are ratios: revenue per user, clicks per session, errors per request. The variance of a ratio X/Y is not simply var(X)/var(Y) -- it involves the covariance.

**Delta method** gives the variance of a function g(X, Y) as:

```
Var(g(X,Y)) ≈ g'(mu)^T * Sigma * g'(mu)
```

For a ratio R = X/Y where mu_X = E[X], mu_Y = E[Y]:

```
Var(R) ≈ (1/mu_Y^2) * [Var(X) + (mu_X/mu_Y)^2 * Var(Y) - 2*(mu_X/mu_Y)*Cov(X,Y)]
```

```python
import numpy as np

def ratio_variance(x, y):
    """Delta method variance for ratio metric x/y."""
    n = len(x)
    mu_x, mu_y = np.mean(x), np.mean(y)
    var_x, var_y = np.var(x, ddof=1), np.var(y, ddof=1)
    cov_xy = np.cov(x, y)[0, 1]
    var_ratio = (1 / mu_y**2) * (var_x + (mu_x / mu_y)**2 * var_y - 2 * (mu_x / mu_y) * cov_xy)
    return var_ratio / n  # standard error of the ratio

# Example: revenue per user
revenue_control = np.random.exponential(50, 1000)
users_control = np.random.poisson(3, 1000)
se = np.sqrt(ratio_variance(revenue_control, users_control))
print(f"Ratio SE: {se:.4f}")
```

**Why it matters:** If you ignore the delta method and naively compute variance of the ratio, your confidence intervals will be wrong, leading to incorrect conclusions about statistical significance.

---

## Q25: What is winsorization and when do you use it?

Winsorization caps extreme values at a specified percentile (e.g., the 1st and 99th percentile) to reduce the influence of outliers.

```python
import numpy as np

def winsorize(data, lower_percentile=0.01, upper_percentile=0.99):
    """Winsorize data at given percentiles."""
    lower = np.percentile(data, lower_percentile * 100)
    upper = np.percentile(data, upper_percentile * 100)
    return np.clip(data, lower, upper)
```

**When to use:** Revenue metrics often have extreme outliers (one user spends $10,000 while most spend $5). These outliers inflate variance and can make a real treatment effect undetectable. Winsorizing at the 99th percentile reduces this while preserving the signal.

**Tradeoff:** Winsorization biases the mean slightly downward (for right-skewed data) but dramatically reduces variance. The bias is usually small compared to the variance reduction benefit.

**Alternative:** Use trimmed means (remove the top/bottom X%) or median instead of mean. These are naturally robust to outliers without explicit capping.

---

## Q26: What is treatment effect heterogeneity (HTE) and why does it matter?

HTE means the treatment effect varies across user subgroups. The average treatment effect (ATE) may be +2% overall, but the effect could be +8% for new users and -1% for power users.

**Why it matters:**
- Shipping a feature that helps new users but hurts power users may not be worth it if power users drive 80% of revenue.
- HTE analysis can reveal *why* a treatment worked, not just *that* it worked.

**How to detect:**
1. Pre-specify subgroups: new vs returning, mobile vs desktop, geography, user tenure.
2. Run the experiment, then compute the treatment effect within each subgroup.
3. Use interaction tests (include treatment x subgroup interaction term in a regression) to test whether differences are statistically significant.

```python
import statsmodels.api as sm
import pandas as pd

# df has columns: converted (0/1), treatment (0/1), is_new_user (0/1)
df['treatment_x_new'] = df['treatment'] * df['is_new_user']
model = sm.Logit(df['converted'], sm.add_constant(df[['treatment', 'is_new_user', 'treatment_x_new']]))
result = model.fit()
print(result.summary())  # check significance of treatment_x_new coefficient
```

**Caution:** Subgroup analyses are exploratory. With many subgroups, some will appear significant by chance. Use them for hypothesis generation, not decision-making, unless pre-specified.

---

## Q27: What is intersectionality in experimentation?

Intersectionality examines how treatment effects differ across the intersection of multiple attributes (e.g., new users on Android in India), not just single attributes.

A treatment may have no effect for "new users" overall and no effect for "Android users" overall, but a large positive effect for "new Android users" specifically. This interaction is invisible if you only look at single-attribute subgroups.

**Practical approach:** Most companies limit intersection analysis to 2-3 key attributes to avoid the combinatorial explosion. Always pre-specify which intersections you care about. Use hierarchical Bayesian models or stratified analysis for robust estimates.

---

## Q28: Describe an experimentation platform's key components.

A mature experimentation platform has:

1. **Traffic split service:** Deterministically assigns users to variants using a hash of user_id + experiment_id. Supports weighted splits (80/20, 90/10) for gradual rollouts.

2. **Bucketing system:** Maps user_id to a bucket (0-9999), and buckets to variants. Ensures a user always sees the same variant across sessions and devices (if user_id is stable).

3. **Universal holdout:** A small percentage of users (e.g., 1%) who never see any experiments. Tracks long-term metrics to calibrate whether cumulative experiment effects are positive.

4. **Metrics pipeline:** Computes primary, secondary, and guardrail metrics for each variant. Uses delta method for ratio metrics, CUPED for variance reduction, and handles multiple testing corrections.

5. **SRM detection:** Automatically flags experiments with sample ratio mismatch before any analysis proceeds.

6. **Experiment management UI:** Create experiments, set targeting rules (e.g., only US users), view results, make ship/rollback decisions.

7. **Notification and archival:** When an experiment concludes, automatically update documentation, archive results, and trigger feature flag removal.

---

## Q29: Walk through the full lifecycle of an experiment.

1. **Hypothesis:** "Changing the checkout button from blue to green will increase conversion by 1% or more."
2. **Metric selection:** Primary = checkout conversion rate. Secondary = add-to-cart rate, time-to-checkout. Guardrails = page load time, error rate, revenue.
3. **Sample size calculation:** Baseline conversion 15%, MDE 1% (absolute), alpha 0.05, power 0.80. Using the formula, ~53,000 users per variant. At 10K daily visitors in treatment group, ~11 days.
4. **Implementation:** Build the green button behind a feature flag. QA both variants. Instrument tracking for both.
5. **Randomization check:** Launch at 50/50. Verify SRM after 24 hours.
6. **Monitoring:** Check guardrails daily. Do not peek at primary metric for significance until sample size is reached.
7. **Analysis:** Compute treatment effect, CI, p-value. Check HTE across key subgroups.
8. **Decision:** Ship if primary metric improved and no guardrail degraded. Document in experiment tracker.
9. **Post-ship:** Remove feature flag. Monitor long-term metrics for 4-8 weeks.

---

## Q30: What is the relationship between confidence intervals, p-values, and practical significance?

- **p-value < 0.05 and CI excludes 0:** Statistically significant. But check the CI width: if it is [0.01%, 0.04%], the effect is real but tiny.
- **p-value >= 0.05 and CI includes 0:** Not significant. But if CI is [-1%, 3%], you might be underpowered -- the effect could be large but you did not have enough data.
- **Practical significance** is about magnitude: "Is a 0.5% improvement in conversion worth the engineering cost of maintaining the new feature?" Only the product team can answer this.

**Best practice:** Always report the point estimate and CI, not just the p-value. The CI tells you the range of plausible effects, which is more informative than a binary significant/not-significant decision.

---

## Worked Example: Designing and Analyzing a Hypothetical A/B Test

**Scenario:** You work at an e-commerce company. The product team wants to test whether adding product reviews (stars + text) to the checkout page increases checkout completion rate. Baseline checkout completion is 22%.

### Step 1: Define Hypothesis and Metrics

- **H0:** Adding reviews to checkout does not change completion rate.
- **H1:** Adding reviews to checkout increases completion rate.
- **Primary metric:** Checkout completion rate (proportion of checkout page visits that result in a purchase).
- **Secondary metrics:** Average order value, time-to-checkout, return rate (30-day).
- **Guardrail metrics:** Page load time, error rate, mobile conversion rate.

### Step 2: Sample Size Calculation

```python
from scipy import stats
import numpy as np

def sample_size_two_proportions(p1, p2, alpha=0.05, power=0.80):
    """Calculate sample size per group for two-proportion z-test."""
    z_alpha = stats.norm.ppf(1 - alpha / 2)  # two-tailed
    z_beta = stats.norm.ppf(power)
    p_bar = (p1 + p2) / 2
    n = ((z_alpha * np.sqrt(2 * p_bar * (1 - p_bar)) +
          z_beta * np.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2) / (p2 - p1) ** 2
    return int(np.ceil(n))

p_control = 0.22
mde = 0.02  # want to detect 2 percentage point increase
p_treatment = p_control + mde  # 0.24

n_per_group = sample_size_two_proportions(p_control, p_treatment)
print(f"Sample size per group: {n_per_group}")
# Output: ~14,800 per group (approximately)
```

**Interpretation:** You need about 14,800 users in each group. If the checkout page gets 5,000 unique visitors per day, the experiment needs at least 6 days (rounding up to 7 to cover full week effects).

### Step 3: Run the Experiment

After 14 days (2 full weeks), you collect:
- Control: 16,200 checkout visits, 3,564 completions (22.0%)
- Treatment: 16,150 checkout visits, 3,876 completions (24.0%)

### Step 4: Analyze Results

```python
from scipy import stats
import numpy as np

# Observed data
x_control, n_control = 3564, 16200
x_treatment, n_treatment = 3876, 16150

# Proportions
p_c = x_control / n_control
p_t = x_treatment / n_treatment
print(f"Control conversion: {p_c:.4f} ({p_c*100:.2f}%)")
print(f"Treatment conversion: {p_t:.4f} ({p_t*100:.2f}%)")
print(f"Absolute difference: {(p_t - p_c)*100:.2f} percentage points")

# Two-proportion z-test
p_pool = (x_control + x_treatment) / (n_control + n_treatment)
se = np.sqrt(p_pool * (1 - p_pool) * (1/n_control + 1/n_treatment))
z_stat = (p_t - p_c) / se
p_value = 2 * (1 - stats.norm.cdf(abs(z_stat)))  # two-tailed

print(f"Z-statistic: {z_stat:.4f}")
print(f"P-value (two-tailed): {p_value:.6f}")

# One-tailed p-value (since we expected improvement)
p_value_one_tail = 1 - stats.norm.cdf(z_stat)
print(f"P-value (one-tailed): {p_value_one_tail:.6f}")

# Confidence interval for the difference
se_diff = np.sqrt(p_c*(1-p_c)/n_control + p_t*(1-p_t)/n_treatment)
z_crit = stats.norm.ppf(0.975)  # 95% CI
ci_lower = (p_t - p_c) - z_crit * se_diff
ci_upper = (p_t - p_c) + z_crit * se_diff
print(f"95% CI for difference: [{ci_lower*100:.3f}%, {ci_upper*100:.3f}%]")

# Effect size (relative lift)
relative_lift = (p_t - p_c) / p_c * 100
print(f"Relative lift: {relative_lift:.1f}%")
```

**Expected output:**
```
Control conversion: 0.2200 (22.00%)
Treatment conversion: 0.2400 (24.00%)
Absolute difference: 2.00 percentage points
Z-statistic: 4.2135
P-value (two-tailed): 0.000025
P-value (one-tailed): 0.000013
95% CI for difference: [1.067%, 2.933%]
Relative lift: 9.1%
```

### Step 5: Interpret

- **P-value** is well below 0.05 -- the result is statistically significant.
- **95% CI** is [1.07%, 2.93%] -- entirely above zero, confirming the improvement.
- **Relative lift** of 9.1% is commercially meaningful (2 percentage points on a 22% baseline).
- **Recommendation:** Ship the treatment. The improvement is both statistically and practically significant, and no guardrail metrics degraded.

### Step 6: Post-Ship Monitoring

After removing the feature flag, monitor for 4 weeks:
- Check for novelty effect (does the lift persist or decay?)
- Monitor return rate (are users buying things they later return because of review influence?)
- Track page load time (reviews add DOM elements -- does this slow the page?)

---

## Common Mistakes

1. **Peeking and stopping early.** Checking results daily and shipping when p first drops below 0.05 inflates false positive rate to 15-30%. Use sequential testing or wait for the planned sample size.

2. **Ignoring SRM.** Shipping results from an experiment with sample ratio mismatch. A 52/48 split when you planned 50/50 means something is broken in randomization -- the results are unreliable.

3. **Using historical data as control.** Comparing this week's conversion (with treatment) to last week's (without). Seasonality, trends, and external events confound the comparison. Always use concurrent control.

4. **Changing the primary metric after seeing results.** This is p-hacking. If your primary metric shows no effect but a secondary metric does, you cannot claim success on the secondary metric. Pre-register the primary.

5. **Running too many experiments simultaneously.** Interactions between experiments can confound results. If experiment A changes the checkout and experiment B changes the search page, users in both treatment groups have a different experience that neither experiment alone would produce.

6. **Not accounting for novelty effects.** Shipping a "winner" that was only winning because it was new. The effect decays within 2-3 weeks. Run experiments for at least 2 full weeks.

7. **Ignoring guardrail metrics.** Shipping a treatment that increases conversion by 1% but also increases page load time by 500ms, which causes a 3% drop in mobile users you did not measure.

8. **Using mean instead of proportion for binary metrics.** Conversion rate is a proportion, not a mean. Use the correct standard error formula for proportions.

9. **Not stratifying by platform.** Mobile and desktop users behave differently. If your treatment group has more mobile users by chance, the difference could be confounded by platform.

10. **Conflating statistical significance with practical significance.** A p-value of 0.001 with a 0.05% absolute improvement is statistically significant but probably not worth shipping. Always check the magnitude of the effect.

11. **Forgetting to account for multiple comparisons.** Testing 10 metrics and reporting the one with p < 0.05 without correction. Use Bonferroni or FDR.

12. **Shipping based on one metric without considering the overall system.** Optimizing click-through rate by using clickbait headlines may increase CTR but decrease long-term user satisfaction.

---

## Chapter Quiz (5 MCQ)

1. What is the primary purpose of guardrail metrics in an A/B test?
   a) To increase statistical power  b) To detect harm on non-primary dimensions  c) To reduce sample size  d) To replace the primary metric
   **Answer: b**

2. Sample Ratio Mismatch (SRM) indicates:
   a) The treatment effect is large  b) The experiment ran too long  c) Something is wrong with the randomization  d) The sample size is sufficient
   **Answer: c**

3. The delta method is used to:
   a) Calculate sample size  b) Estimate the variance of a ratio metric  c) Correct for multiple testing  d) Reduce novelty effects
   **Answer: b**

4. Multi-armed bandits are preferred over A/B testing when:
   a) You need a rigorous statistical answer  b) The cost of serving the worse variant is high  c) You want to publish results  d) SUTVA is violated
   **Answer: b**

5. Winsorization is used to:
   a) Increase statistical power  b) Handle missing data  c) Reduce the influence of extreme outliers  d) Correct for multiple comparisons
   **Answer: c**

---

## Summary

A/B testing is the gold standard for causal inference in product decisions, but it requires careful design to produce valid results. Key principles: randomize properly, pre-register your primary metric, calculate sample size before starting, monitor guardrails, and resist the urge to peek. The statistical tools (t-tests, CIPED, delta method, sequential testing) are important but secondary to getting the experiment design right. Always ask: "Is this result statistically significant AND practically significant AND robust to the threats listed above?" If yes, ship with confidence. If no, iterate on the design.

---

## Practical Takeaways

- Always check SRM before analyzing results.
- Run experiments for complete weeks to avoid day-of-week confounding.
- Pre-register your primary metric and do not change it after seeing data.
- Use CUPED and delta method for variance reduction on ratio metrics.
- Report confidence intervals, not just p-values.
- Monitor guardrail metrics and stop if they degrade.
- For ratio metrics (revenue/user, clicks/session), use the delta method for correct standard errors.
- Use winsorization for revenue-like metrics with heavy tails.
- Check treatment effect heterogeneity across key subgroups.
