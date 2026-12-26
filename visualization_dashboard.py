
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import plotly.express as px

# Sample hackathon project data
data = {
    "Module": ["AI", "ML", "Web", "Security", "Database"],
    "Accuracy": [92, 88, 95, 85, 90],
    "Response_Time": [120, 150, 100, 180, 140]
}

df = pd.DataFrame(data)

# Matplotlib visualization
plt.figure(figsize=(9, 5))
plt.bar(df["Module"], df["Accuracy"])
plt.title("Module-wise Accuracy")
plt.xlabel("Project Modules")
plt.ylabel("Accuracy (%)")
plt.ylim(0, 100)
plt.tight_layout()
plt.savefig("accuracy_chart.png")
plt.close()

# Seaborn visualization
plt.figure(figsize=(9, 5))
sns.barplot(data=df, x="Module", y="Response_Time")
plt.title("Module Response Time")
plt.tight_layout()
plt.savefig("response_chart.png")
plt.close()

# Plotly interactive chart
fig = px.bar(
    df,
    x="Module",
    y="Accuracy",
    title="Interactive Project Performance Dashboard"
)
fig.write_html("interactive_dashboard.html")

print("Dashboard visualizations generated successfully!")
print(df.describe())
