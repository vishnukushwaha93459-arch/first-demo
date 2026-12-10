import matplotlib.pyplot as plt
import seaborn as sns

# Data (4 Simple Lists)
months = ["Jan", "Feb", "Mar", "Apr"]
sales = [100, 200, 150, 300]
profit = [20, 50, 35, 80]
items = ["Pen", "Book", "Bag", "Bottle"]

# Screen size set kiya
plt.figure(figsize=(12, 6))

# Plot 1: Line Chart
plt.subplot(2, 3, 1)
sns.lineplot(x=months, y=sales, marker="o")
plt.title("1. Monthly Sales")

# Plot 2: Bar Chart
plt.subplot(2, 3, 2)
sns.barplot(x=items, y=sales)
plt.title("2. Item Sales")

# Plot 3: Scatter Chart
plt.subplot(2, 3, 3)
sns.scatterplot(x=sales, y=profit)
plt.title("3. Sales vs Profit")

# Plot 4: Box Chart
plt.subplot(2, 3, 4)
sns.boxplot(y=profit)
plt.title("4. Profit Box")

# Plot 5: Pie Chart
plt.subplot(2, 3, 5)
plt.pie(sales, labels=items, autopct="%1.0f%%")
plt.title("5. Sales Share")

# Plot 6: Histogram
plt.subplot(2, 3, 6)
sns.histplot(sales)
plt.title("6. Sales Count")

# Save aur Show
plt.tight_layout()
plt.savefig("dashboard.png")
plt.show()