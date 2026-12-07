import pandas as pd 
import matplotlib.pyplot as plt 

udaiveersingh = pd.read_csv("retail_inventory_sales_cleaned.csv")


store_sales = udaiveersingh.groupby("store")["revenue"].sum()
category_sales = udaiveersingh.groupby("category")["revenue"].sum()
monthly_sales = udaiveersingh.groupby("transaction_date")["revenue"].sum()
item_profit = udaiveersingh.groupby("item")["gross_profit"].sum()
category_units = udaiveersingh.groupby("category")["units_sold"].sum()
supplier_sales = udaiveersingh.groupby("supplier")["revenue"].sum()
store_profit = udaiveersingh.groupby("store")["gross_profit"].sum()
item_analysis = udaiveersingh.groupby("item")[["revenue", "cost_of_goods"]].sum()


plt.figure(figsize=(10, 6))
plt.bar(
    category_sales.index,
    category_sales.values,
    color="seagreen",
    edgecolor="black"
)
plt.title("Category-wise Sales Performance", fontsize=16, fontweight="bold")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue")
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()


plt.figure(figsize=(12, 6))
plt.barh(
    item_profit.index,
    item_profit.values,
    color="mediumseagreen",
    edgecolor="black"
)
plt.title("Item-wise Profit Analysis", fontsize=16, fontweight="bold")
plt.xlabel("Gross Profit")
plt.ylabel("Product Item")
plt.grid(axis="x", linestyle="--", alpha=0.4)
plt.tight_layout()
# plt.savefig("Profit_Analysis.png",dpi=300)
plt.show()


plt.figure(figsize=(10, 6))
plt.barh(
    supplier_sales.index,
    supplier_sales.values,
    color="teal",
    edgecolor="black"
)
plt.title("Supplier-wise Revenue Analysis", fontsize=16, fontweight="bold")
plt.xlabel("Total Revenue")
plt.ylabel("Supplier")
plt.grid(axis="x", linestyle="--", alpha=0.4)
plt.tight_layout()
# plt.savefig("Supplier_revenue.png",dpi=300)
plt.show()


plt.figure(figsize=(8,5))
plt.bar(
    store_sales.index,
    store_sales.values
)
plt.title("Store Wise Sales")
plt.xlabel("Store")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
# plt.savefig("Store_Sales.png",dpi=300)
plt.show()



plt.figure(figsize=(8,5))
plt.barh(
    category_sales.index,
    category_sales.values
)
plt.title("Category Wise Sales")
plt.xlabel("Revenue")
plt.ylabel("Category")
plt.tight_layout()
# plt.savefig("Category_sales.png",dpi=300)
plt.show()



plt.figure(figsize=(7,7))
plt.pie(
    category_sales.values,
    labels=category_sales.index,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Category Sales Distribution")
# plt.savefig("Pie_chart.png",dpi=300)
plt.show()



plt.figure(figsize=(8,5))
plt.hist(
    udaiveersingh["revenue"],
    bins=10
)
plt.title("Revenue Distribution")
plt.xlabel("Revenue")
plt.ylabel("Frequency")
plt.tight_layout()
# plt.savefig("Revenue_distarbution.png",dpi=300)
plt.show()


plt.figure(figsize=(8,5))
plt.boxplot(
    udaiveersingh["gross_profit"].dropna()
)
plt.title("Gross Profit Distribution")
plt.ylabel("Gross Profit")
plt.tight_layout()
# plt.savefig("boxplot_chart.png",dpi=300)
plt.show()



plt.figure(figsize=(9,5))
plt.scatter(
    udaiveersingh["units_sold"],
    udaiveersingh["revenue"],
    color="teal",
    alpha=0.6,
    edgecolor="black"
)
plt.title("Units Sold vs Revenue", fontsize=15, fontweight="bold")
plt.xlabel("Units Sold")
plt.ylabel("Revenue")
plt.grid(alpha=0.3)
plt.tight_layout()
# plt.savefig("Units_sold vs Revenue.png",dpi=300)
plt.show()



plt.figure(figsize=(7,7))
plt.pie(
    category_sales.values,
    labels=category_sales.index,
    autopct="%1.1f%%",
    startangle=90,
    wedgeprops={"width": 0.4, "edgecolor": "white"}
)
plt.title("Category Sales Distribution")
plt.tight_layout()
# plt.savefig("Category_sales_distrabution.png",dpi=300)
plt.show()


udaiveersingh["transaction_date"] = pd.to_datetime(
    udaiveersingh["transaction_date"]
)
monthly_revenue = udaiveersingh.groupby(
    udaiveersingh["transaction_date"].dt.to_period("M")
)["revenue"].sum()



plt.figure(figsize=(10,5))
plt.fill_between(
    monthly_revenue.index.astype(str),
    monthly_revenue.values,
    alpha=0.4,
    color="seagreen"
)
plt.plot(
    monthly_revenue.index.astype(str),
    monthly_revenue.values,
    marker="o",
    color="darkgreen"
)
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.grid(alpha=0.3)
plt.tight_layout()
# plt.savefig("Monthly_revenue.png",dpi=300)
plt.show()


top_items = udaiveersingh.groupby("item")["revenue"].sum().nlargest(10)
plt.figure(figsize=(10,6))
plt.barh(
    top_items.index,
    top_items.values,
    color="steelblue",
    edgecolor="black"
)
plt.title("Top 10 Items by Revenue")
plt.xlabel("Revenue")
plt.ylabel("Items")
plt.gca().invert_yaxis()
plt.tight_layout()
# plt.savefig("Top_revenue.png",dpi=300)
plt.show()


plt.figure(figsize=(9,5))
plt.scatter(
    udaiveersingh["cost_of_goods"],
    udaiveersingh["revenue"],
    color="darkorange",
    alpha=0.6
)
plt.title("Cost vs Revenue Analysis")
plt.xlabel("Cost of Goods")
plt.ylabel("Revenue")
plt.grid(alpha=0.3)
plt.tight_layout()
# plt.savefig("Cost vs revenue_analysis.png",dpi=300)
plt.show()





fig, ax = plt.subplots(2, 4, figsize=(22, 12))

# 1. Store Wise Sales - Bar Chart
ax[0,0].bar(store_sales.index, store_sales.values)
ax[0,0].set_title("Store Wise Sales")
ax[0,0].set_xlabel("Store")
ax[0,0].set_ylabel("Revenue")

# 2. Category Wise Sales - Pie Chart
ax[0,1].pie(
    category_sales.values,
    labels=category_sales.index,
    autopct="%1.1f%%",
    startangle=90
)
ax[0,1].set_title("Category Wise Sales")

# 3. Monthly Sales - Line Chart
ax[0,2].plot(monthly_sales.index, monthly_sales.values, marker="o")
ax[0,2].set_title("Monthly Sales")
ax[0,2].set_xlabel("Date")
ax[0,2].set_ylabel("Revenue")
ax[0,2].tick_params(axis="x", rotation=45)

# 4. Item Wise Profit - Horizontal Bar
ax[0,3].barh(item_profit.index, item_profit.values)
ax[0,3].set_title("Item Wise Profit")
ax[0,3].set_xlabel("Profit")

# 5. Category Units Sold - Bar Chart
ax[1,0].bar(category_units.index, category_units.values)
ax[1,0].set_title("Category Units Sold")
ax[1,0].set_xlabel("Category")
ax[1,0].set_ylabel("Units Sold")

# 6. Supplier Wise Sales - Bar Chart
ax[1,1].bar(supplier_sales.index, supplier_sales.values)
ax[1,1].set_title("Supplier Wise Sales")
ax[1,1].set_xlabel("Supplier")
ax[1,1].set_ylabel("Revenue")

# 7. Store Wise Profit - Line Chart
ax[1,2].plot(store_profit.index, store_profit.values, marker="o")
ax[1,2].set_title("Store Wise Profit")
ax[1,2].set_xlabel("Store")
ax[1,2].set_ylabel("Profit")

# 8. Item Revenue vs Cost - Scatter Chart
ax[1,3].scatter(
    item_analysis["revenue"],
    item_analysis["cost_of_goods"]
)
ax[1,3].set_title("Revenue vs Cost")
ax[1,3].set_xlabel("Revenue")
ax[1,3].set_ylabel("Cost")

fig.suptitle(
    "Retail Inventory & Sales Analysis Dashboard",
    fontsize=18
)
plt.tight_layout(rect=[0, 0, 1, 0.95])

# plt.savefig(
#     "Retail_Inventory_Dashboard.png",
#     dpi=300,
#     bbox_inches="tight"
# )
plt.show()

























































































