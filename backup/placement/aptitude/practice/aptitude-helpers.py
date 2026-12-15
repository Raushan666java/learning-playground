"""
Aptitude formula helpers — runnable & verifiable.
Run: python aptitude-helpers.py
"""

import math


# ---------- Percentages ----------

def net_percent_change(a, b):
    """Net % change after +a% then +b% (use negative for decrease)."""
    return a + b + (a * b) / 100


# ---------- Profit / Loss ----------

def profit_percent(cp, sp):
    return (sp - cp) / cp * 100


def selling_price(cp, profit_pct):
    return cp * (1 + profit_pct / 100)


def discount_selling_price(marked_price, discount_pct):
    return marked_price * (1 - discount_pct / 100)


def single_discount(d1, d2):
    """Single discount equivalent to successive discounts d1%, d2%."""
    return (1 - (1 - d1 / 100) * (1 - d2 / 100)) * 100


# ---------- SI / CI ----------

def simple_interest(principal, rate, years):
    return principal * rate * years / 100


def compound_interest(principal, rate, years):
    return principal * (1 + rate / 100) ** years - principal


def ci_minus_si_2y(principal, rate):
    """CI - SI difference for 2 years: P * (R/100)^2"""
    return principal * (rate / 100) ** 2


def ci_minus_si_3y(principal, rate):
    """CI - SI difference for 3 years: P*(R/100)^2*(3 + R/100)"""
    return principal * (rate / 100) ** 2 * (3 + rate / 100)


# ---------- Time, Speed & Distance ----------

def kmhr_to_ms(kmhr):
    return kmhr * 5 / 18


def ms_to_kmhr(ms):
    return ms * 18 / 5


def avg_speed_equal_distances(a, b):
    """Average speed for equal distances at speeds a and b (km/hr)."""
    return 2 * a * b / (a + b)


def time_to_cross_trains(len1, len2, speed1, speed2, opposite=True):
    """Time (s) for two trains to cross. Speeds in km/hr, lengths in m."""
    relative = speed1 + speed2 if opposite else abs(speed1 - speed2)
    return (len1 + len2) / kmhr_to_ms(relative)


# ---------- Time & Work ----------

def work_together_days(a, b):
    """Days when A takes a days and B takes b days to finish alone."""
    return a * b / (a + b)


def pipes_fill_time(fill_a, fill_b, empty_c=float('inf')):
    """Hours to fill tank with two fill pipes and one emptying pipe."""
    rate = 1 / fill_a + 1 / fill_b - (1 / empty_c if empty_c != float('inf') else 0)
    return 1 / rate


def men_days(m1, d1, m2):
    """Days for m2 men to do the work m1 men did in d1 days."""
    return m1 * d1 / m2


# ---------- Ratio ----------

def share(amount, ratio_parts, index):
    return amount * ratio_parts[index] / sum(ratio_parts)


def combine_ratios(a_b, b_c):
    """Combine a:b and b:c into a:b:c tuple. Example: (2,3),(4,5) -> (8,12,15)."""
    a, b1 = a_b
    b2, c = b_c
    lcm_b = math.lcm(b1, b2)
    return (a * (lcm_b // b1), lcm_b, c * (lcm_b // b2))


# ---------- Permutations / Combinations / Probability ----------

def npr(n, r):
    return math.factorial(n) // math.factorial(n - r)


def ncr(n, r):
    return math.factorial(n) // (math.factorial(r) * math.factorial(n - r))


def arrangements_with_repeats(total, *repeated_counts):
    """Ways to arrange letters with repeats, e.g. arrangements_with_repeats(5, 2) for APPLE."""
    denom = 1
    for count in repeated_counts:
        denom *= math.factorial(count)
    return math.factorial(total) // denom


def probability(favorable, total):
    return favorable / total


# ---------- Number Systems ----------

def remainder_by_cyclicity(base, exp, mod):
    """Remainder of base^exp mod mod using cycle detection."""
    seen = {}
    sequence = []
    value = base % mod
    while value not in seen:
        seen[value] = len(sequence)
        sequence.append(value)
        value = (value * base) % mod
    cycle_start = seen[value]
    cycle = sequence[cycle_start:]
    return cycle[(exp - cycle_start - 1) % len(cycle)] if exp >= cycle_start else sequence[exp - 1]


if __name__ == "__main__":
    assert net_percent_change(20, -20) == -4
    assert profit_percent(100, 105) == 5
    assert discount_selling_price(140, 25) == 105
    assert abs(single_discount(20, 10) - 28) < 1e-9
    assert round(compound_interest(10000, 10, 2)) == 2100
    assert round(ci_minus_si_2y(10000, 10)) == 100
    assert round(ci_minus_si_3y(10000, 10)) == 310
    assert simple_interest(8000, 12.5, 3) == 3000
    assert avg_speed_equal_distances(60, 40) == 48
    assert abs(time_to_cross_trains(120, 180, 60, 40) - 10.8) < 0.1
    assert work_together_days(10, 15) == 6
    assert abs(pipes_fill_time(12, 15, 20) - 10) < 1e-9
    assert men_days(6, 10, 15) == 4
    assert share(4200, [2, 3, 5], 2) == 2100
    assert combine_ratios((2, 3), (4, 5)) == (8, 12, 15)
    assert npr(9, 4) == 3024
    assert ncr(10, 2) == 45
    assert arrangements_with_repeats(5, 2) == 60
    assert probability(ncr(4, 2), ncr(10, 2)) == 2 / 15
    assert remainder_by_cyclicity(2, 100, 7) == 2
    assert remainder_by_cyclicity(7, 100, 5) == 1
    assert remainder_by_cyclicity(3, 100, 8) == 1
    print("Aptitude helpers: ALL TESTS PASSED")
