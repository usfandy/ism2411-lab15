#1 I think my charts are easy to understand because they have a clear title and label. something I could add to improve it would be adding a dollar amount directly to the bar
#2 Q1: South generated $610,185.68 in revenue, which is 28.56% above the average regional revenue.
#2 Q2: December generated $200,429.03 in revenue, which is 25.88% above the average monthly revenue.
#2 Q3: The mean order size was $412.76, while the median was $145.00, suggesting that large orders pulled the mean upward.
#3 Honestly, I struggled understanding the chart code itself. But like anything else, its something that once you use a lot you get used to it

import pandas as pd
import matplotlib.pyplot as plt
import os
import seaborn as sns

os.makedirs("charts", exist_ok=True)

# Exercise 1
# Which region generates the most revenue?

df = pd.read_csv("data/clean_sales.csv" , parse_dates=["order_date"])

print(df.head())

print(df.groupby("region")["revenue"].sum().reset_index())

df["month"] = df["order_date"].dt.month

print(df.info())
by_region = df.groupby("region").agg({"revenue": "sum", "order_id": "count"}).reset_index()

by_region["aov"] = by_region["revenue"] / by_region["order_id"] #calculating average order value (aov)

print(by_region.sort_values("aov", ascending=False))

by_region = by_region.sort_values("revenue", ascending=False)

plt.bar(by_region["region"], by_region["revenue"], color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()
plt.close() # The South region generated the highest total revenue at $610,185.68.

# Exercise 2
# How does revenue change throughout the year?

by_region = (df.groupby("region")['revenue'].sum().reset_index().sort_values('revenue', ascending=False))

print(by_region)

by_month = df.groupby("month")["revenue"].sum().reset_index()

print(by_month)

by_month["month"] = by_month["month"].astype(int)

plt.plot(by_month["month"], by_month["revenue"], marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.show()
plt.close() # December had the highest revenue at $200,429.03, which was 25.88% above the average monthly revenue.

# Exercise 3
# How is order revenue distributed?

sns.histplot(data=df, x="revenue", bins=20, color="steelblue") # like you said in class, seaborn is more advanced. In this case, it allowed me to specify the dataframe and column directly
plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.show()
plt.close()

print("Median order size:", df["revenue"].median())
print("Mean order size:", df["revenue"].mean())

# the distribution is skewed to the right bc large orders pull the mean upward, making the median a better representation of the typical order

# Exercise 4 - Custom business question
#  Which product category generates the most revenue?
# I chose a bar chart because it makes comparing revenue across categories easier.

by_category = df.groupby("product_category")["revenue"].sum().reset_index()
by_category = by_category.sort_values("revenue", ascending=False)

print(by_category)

plt.barh(by_category["product_category"], by_category["revenue"], color="seagreen")
plt.title("Total Revenue by Product Category")
plt.xlabel("Revenue ($)")
plt.ylabel("Product Category")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.show()
plt.close()

# Exercise 6
# The South region has the most orders with 1,465 orders.
# The North region has the highest average order value at $459.07.

