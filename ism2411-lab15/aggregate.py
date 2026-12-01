import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import calendar

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

# Exercise 1
# Which region generates the highest total revenue?

print("Q1: Revenue by region")

by_region = (df.groupby("region")['revenue'].sum().reset_index()
             .sort_values('revenue', ascending=False))

print(by_region)

plt.figure(figsize=(8, 5))
plt.bar(by_region["region"], by_region["revenue"], color="#08a42c")

plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()

plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

top_region = by_region.iloc[0]
average_revenue = by_region["revenue"].mean()

percentage = (top_region["revenue"] - average_revenue) / average_revenue * 100

print(f"{top_region['region']} generated ${top_region['revenue']:,.2f}, "
      f"which is {percentage:.2f}% above the regional average.")

# The South region generated the highest total revenue of $605,454.95, which is 28.61% above the regional average.

# Exercise 2
# Which month generates the highest revenue?

print("Q2: Monthly revenue trend")

df["month"] = df["order_date"].dt.month

by_month = df.groupby("month")["revenue"].sum().reset_index()

print(by_month)

plt.figure(figsize=(10, 5))

plt.plot(by_month["month"], by_month["revenue"],
         marker="o", color="#008080")

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13))
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

plt.savefig("charts/q2_monthly_trend.png")
plt.close()

peak_month = by_month.loc[by_month["revenue"].idxmax()]
monthly_average = by_month["revenue"].mean()

percentage = (peak_month["revenue"] - monthly_average) / monthly_average * 100

print("Peak month:", calendar.month_name[int(peak_month["month"])])
print(f"Peak revenue: ${peak_month['revenue']:,.2f}")
print(f"Percentage above average: {percentage:.2f}%")

# December generated the highest monthly revenue of $199,684.11, which was 26.48% above the monthly average.

# Exercise 3
# How are order values distributed?

print("Q3: Order size distribution")

plt.figure(figsize=(8, 5))

plt.hist(df["revenue"], bins=20, color = "#6495ED", edgecolor="#000000")

plt.title("Distribution of Order Revenue")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()

plt.savefig("charts/q3_order_distribution.png")
plt.close()

mean_order = df["revenue"].mean()
median_order = df["revenue"].median()

print(f"Mean order size: ${mean_order:,.2f}")
print(f"Median order size: ${median_order:,.2f}")

# The distribution is right-skewed, so the median is a better measure of a typical order because a few unusually large orders pull the mean upward.

# Exercise 4
# Which region has the highest average order value?

print("Q4: Average order value by region")

region_summary = df.groupby("region").agg(
    {"revenue": "sum", "order_id": "count"}
).reset_index()

region_summary["aov"] = (
    region_summary["revenue"] / region_summary["order_id"]
)

by_aov = region_summary.sort_values("aov", ascending=False)

print(by_aov)

# I chose a bar chart because it makes it easy to compare average order values across different regions.

plt.figure(figsize=(8, 5))

plt.bar(by_aov["region"], by_aov["aov"], color="#2E8B57")

plt.title("Average Order Value by Region")
plt.xlabel("Region")
plt.ylabel("Average Order Value ($)")
plt.tight_layout()

plt.savefig("charts/q4_custom.png")
plt.close()

# Exercise 5

plt.figure(figsize=(8, 5))

sns.barplot(data=by_region, x="region", y="revenue", color="#4682B4")

plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()

plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

# Seaborn allows me to use DataFrame column names directly, making the code easier to read than Matplotlib.

# Exercise 6

print("Exercise 6: Multiple aggregations")

print(region_summary)

most_orders = region_summary.loc[
    region_summary["order_id"].idxmax()
]

highest_aov = region_summary.loc[
    region_summary["aov"].idxmax()
]

print(f"{most_orders['region']} has the most orders, " 
      f"with {most_orders['order_id']} orders.")

print(f"{highest_aov['region']} has the highest average "
      f"order value of ${highest_aov['aov']:,.2f}.")

# The South has the most orders, with 1465 orders.
# The North has the highest average order value of $454.00.

# Question 1: I think someone who has never seen the dataset could understand the main findings because each chart has a clear title, axis labels, and an appropriate chart type.
# Sorting the bar charts from highest to lowest also makes comparisions easier. However, adding data labels to the bar charts could help readers identify the exact values more quickly.

# Question 2:
# Q1: The South region generated $605,454.95 in revenue, which was 28.61% above the regional average.
# Q2: December generated $199,684.11 in revenue, which was 26.48% above the monthly average.
# Q3: The mean order size was $409.32, compared to a median of $144.99. The distribution was right-skewed, making the median a better measure of a typical order.

# Question 3: The most challenging part was calculating the percentage above the average and interpreting the distribution of order values. This lab helped me understand how to use aggregation and visualization to answer business questions. I think this practice will help me feel more prepared for the capstone project.
