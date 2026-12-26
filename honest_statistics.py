
import statistics

# Hackathon project test results
test_scores = [78, 82, 85, 90, 88, 76, 95, 84, 89, 83]

# Basic statistical analysis
total = len(test_scores)
average = statistics.mean(test_scores)
median = statistics.median(test_scores)
minimum = min(test_scores)
maximum = max(test_scores)
std_dev = statistics.stdev(test_scores)

# Display results
print("HACKATHON TEST RESULTS")
print("-" * 35)

print(f"Total Samples: {total}")
print(f"Average Score: {average:.2f}")
print(f"Median Score: {median:.2f}")
print(f"Minimum Score: {minimum}")
print(f"Maximum Score: {maximum}")
print(f"Standard Deviation: {std_dev:.2f}")

# Honest interpretation
print("\nDATA INTERPRETATION")
print(f"The average score is {average:.2f}.")
print(f"Scores range from {minimum} to {maximum}.")

print("\nLimitations:")
print("- Results are based on only 10 samples.")
print("- This sample may not represent all users.")
print("- Test scores do not guarantee real-world performance.")
print("- Correlation does not establish causation.")

# Simple frequency distribution
print("\nSCORE DISTRIBUTION")
ranges = {
    "Below 80": 0,
    "80-89": 0,
    "90 and above": 0
}

for score in test_scores:
    if score < 80:
        ranges["Below 80"] += 1
    elif score < 90:
        ranges["80-89"] += 1
    else:
        ranges["90 and above"] += 1

for category, count in ranges.items():
    print(f"{category}: {count} samples")
