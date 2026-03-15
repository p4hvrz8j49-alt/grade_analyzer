import pandas as pd
import matplotlib.pyplot as plt

# Load the data
df = pd.read_csv("grades.csv")

# Calculate average grade per student
df["average"] = df[["math", "science", "english", "french"]].mean(axis=1)

# Show results in the terminal
print("=== Student Grade Report ===")
print(df[["student", "average"]].sort_values("average", ascending=False))

# Find best and worst student
best = df.loc[df["average"].idxmax(), "student"]
worst = df.loc[df["average"].idxmin(), "student"]
print(f"\n🏆 Best student: {best}")
print(f"⚠️  Needs support: {worst}")

# Create a bar chart
plt.figure(figsize=(10, 5))
plt.bar(df["student"], df["average"], color="steelblue")
plt.title("Average Grades per Student")
plt.xlabel("Student")
plt.ylabel("Average Grade (/20)")
plt.ylim(0, 20)
plt.tight_layout()
plt.savefig("grades_chart.png")
plt.show()
print("\n✅ Chart saved as grades_chart.png")