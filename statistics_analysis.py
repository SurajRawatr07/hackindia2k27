
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

# Sample Hackathon Project Data
data = {
    "Team": ["Team A", "Team B", "Team C", "Team D",
             "Team E", "Team F", "Team G", "Team H"],
    "Score": [85, 78, 92, 67, 88, 74, 95, 81],
    "Testing_Time": [12, 15, 10, 18, 11, 16, 9, 14],
    "Test_Passed": [90, 82, 96, 70, 91, 79, 98, 85]
}

df = pd.DataFrame(data)

# 1. Descriptive Statistics
print("STATISTICAL SUMMARY")
print(df.describe())

# 2. Mean, Median and Mode
scores = df["Score"]

print("\nMean:", scores.mean())
print("Median:", scores.median())
print("Mode:", scores.mode().tolist())

# 3. Standard Deviation and Variance
print("\nStandard Deviation:", scores.std())
print("Variance:", scores.var())

# 4. Correlation Analysis
correlation = df["Score"].corr(df["Testing_Time"])
print("\nScore vs Testing Time Correlation:", correlation)

# 5. Sample Analysis
sample = df["Score"].sample(n=4, random_state=42)
print("\nRandom Sample:")
print(sample)

# 6. Confidence Interval for Mean Score
mean = scores.mean()
sem = stats.sem(scores)
confidence = stats.t.interval(
    0.95,
    df=len(scores) - 1,
    loc=mean,
    scale=sem
)
print("\n95% Confidence Interval:", confidence)

# 7. Hypothesis Testing
group_a = np.array([85, 78, 92, 88])
group_b = np.array([67, 74, 81, 70])

t_stat, p_value = stats.ttest_ind(group_a, group_b)

print("\nT-Test Statistic:", t_stat)
print("P-Value:", p_value)

if p_value < 0.05:
    print("Statistically significant difference detected.")
else:
    print("No statistically significant difference detected.")

# 8. Visualize Data
plt.figure(figsize=(9, 5))
plt.bar(df["Team"], df["Score"])
plt.title("Hackathon Team Scores")
plt.xlabel("Teams")
plt.ylabel("Scores")
plt.tight_layout()
plt.savefig("hackathon_statistics.png")
plt.show()

# Honest Reporting
print("\nREPORTING NOTE:")
print("This analysis uses only 8 sample teams.")
print("Results should not be generalized to all hackathons.")
print("Correlation does not establish causation.")
