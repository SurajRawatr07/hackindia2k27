
import numpy as np
import scipy.stats as stats
import statsmodels.api as sm

# Sample hackathon test results
scores = np.array([78, 82, 85, 90, 88, 76, 95, 84, 89, 83])

# Descriptive statistics
print("Mean:", np.mean(scores))
print("Median:", np.median(scores))
print("Standard Deviation:", np.std(scores, ddof=1))

# Confidence interval
confidence = stats.t.interval(
    0.95,
    df=len(scores) - 1,
    loc=np.mean(scores),
    scale=stats.sem(scores)
)
print("95% Confidence Interval:", confidence)

# Hypothesis testing
group_a = [75, 80, 82, 78, 85]
group_b = [85, 88, 90, 87, 92]

t_stat, p_value = stats.ttest_ind(group_a, group_b)

print("T-Test Statistic:", t_stat)
print("P-Value:", p_value)

# Linear regression
X = sm.add_constant(np.arange(1, 11))
y = scores

model = sm.OLS(y, X).fit()

print(model.summary())
