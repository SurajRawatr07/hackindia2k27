
import pandas as pd
import matplotlib.pyplot as plt

# Hackathon project performance data
data = {
    "Test Case": ["TC-01", "TC-02", "TC-03", "TC-04", "TC-05",
                  "TC-06", "TC-07", "TC-08"],
    "Response Time (ms)": [120, 145, 110, 180, 135, 160, 125, 150],
    "Success Rate (%)": [95, 92, 98, 85, 94, 89, 96, 91]
}

df = pd.DataFrame(data)

# Dashboard summary
print("HACKATHON PROJECT DASHBOARD")
print("-" * 35)
print("Average Response Time:", df["Response Time (ms)"].mean(), "ms")
print("Average Success Rate:", df["Success Rate (%)"].mean(), "%")

# Visualize success rate
plt.figure(figsize=(10, 5))
plt.bar(df["Test Case"], df["Success Rate (%)"])

plt.title("Project Test Success Rate")
plt.xlabel("Test Cases")
plt.ylabel("Success Rate (%)")
plt.ylim(0, 100)

plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

plt.savefig("project_dashboard.png")
plt.show()

# Honest reporting
print("\nDATA LIMITATIONS")
print("- Results represent only 8 test cases.")
print("- Test data is illustrative, not production data.")
print("- Success rate does not guarantee real-world reliability.")
