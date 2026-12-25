
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# Sample Hackathon Performance Dataset
data = {
    "Team": ["Alpha", "Beta", "Gamma", "Delta", "Omega"],
    "Score": [92, 78, 88, 65, 95],
    "Projects": [5, 3, 4, 2, 6],
    "Completion": [95, 80, 90, 70, 98]
}

df = pd.DataFrame(data)

# 1. Matplotlib Bar Chart
plt.figure(figsize=(9, 5))
plt.bar(df["Team"], df["Score"])
plt.title("Hackathon Team Scores")
plt.xlabel("Team")
plt.ylabel("Score")
plt.tight_layout()
plt.savefig("team_scores.png")
plt.show()

# 2. Seaborn Scatter Plot
plt.figure(figsize=(9, 5))
sns.scatterplot(
    data=df,
    x="Projects",
    y="Score",
    hue="Team",
    s=150
)
plt.title("Projects vs Performance")
plt.tight_layout()
plt.savefig("projects_performance.png")
plt.show()

# 3. Plotly Interactive Chart
fig = px.bar(
    df,
    x="Team",
    y="Completion",
    color="Team",
    title="Team Project Completion Rate",
    labels={
        "Team": "Hackathon Team",
        "Completion": "Completion (%)"
    }
)
fig.show()

# 4. Statistical Summary
print("Dataset Summary:")
print(df.describe())

print("\nTeam Performance:")
print(df.sort_values("Score", ascending=False))

print("\nData Visualization completed successfully.")
