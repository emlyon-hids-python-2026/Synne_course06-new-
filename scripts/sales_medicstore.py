import pandas as pd

sales_MS1 = pd.read_csv("data/Sales_MedicStore_part1.csv", sep=";")
sales_MS2 = pd.read_csv("data/Sales_MedicStore_part2.csv", sep=";")
mapping = pd.read_excel("data/Mapping.xlsx")
sales = pd.concat([sales_MS1, sales_MS2], ignore_index=True)
print(sales_MS1.shape)
print(sales_MS2.shape)
print(sales.shape)
print(sales.columns)
print(mapping.columns)
total_sales = pd.merge(sales, mapping, left_on="Sub-Category", right_on="Sub-Category")
print(sales.shape)
print(mapping.shape)
print(total_sales.shape)
total_sales["total sales"] = total_sales["Quantity"] * total_sales["Unit Price"]
print(total_sales.columns)
print(total_sales.shape)
print(total_sales.head())
total_sales.to_excel("data/total_sales.xlsx")
print(
    "1. What is the number of lines and columns in our original datasets and in our final dataset ?"
)
print(
    "number of lines and columns in Sales_Medicstore_part1: Lines:",
    sales_MS1.shape[0],
    "Columns:",
    sales_MS1.shape[1],
)
print(
    "number of lines and columns in Sales_Medicstore_part2: Lines:",
    sales_MS2.shape[0],
    "Columns:",
    sales_MS2.shape[1],
)
print(
    "number of lines and columns in Mapping: Lines:",
    mapping.shape[0],
    "Columns:",
    mapping.shape[1],
)
print("2. What are the column names in the final dataset ?")
print(
    "number of lines and columns in the final dataset: Lines:",
    total_sales.shape[0],
    "Columns:",
    total_sales.shape[1],
)
print("3. What are the top 5 lines of our dataset ?")
print(total_sales.head())
print("4. What are the last 5 lines of our dataset ?")
print(total_sales.tail())
print("5. Make a general statistical description of all the dataset")
print(total_sales.describe())
# **Business questions from the operational team:**
print("1. How many orders do we have ?")
total_orders = total_sales["Order ID"].nunique()
print(total_orders)
print("2. What is the total sales amount ?")
print(total_sales["total sales"].sum())
print("3. Who is the top 3 customers that makes the most purchases (order count)")
print(
    total_sales.groupby("Customer Name")["Order ID"]
    .nunique()
    .sort_values(ascending=False)
    .head(3)
)
print("4. What is the total Sales for France ?")
sales_france = total_sales["Country"] == "France"
france_total_sale = total_sales[sales_france]["total sales"].sum()
print(france_total_sale)
print(
    "5. How much does the total Sales for France represent compare to the total global Sales"
)
global_total_sale = total_sales["total sales"].sum()
ratio_sales_france = france_total_sale / global_total_sale * 100
print(ratio_sales_france)

dict_question_1 = {
    "Number of lines in Sales_MedicStore_part1": sales_MS1.shape[0],
    "Number of columns in Sales_MedicStore_part1": sales_MS1.shape[1],
    "Number of lines in Sales_MedicStore_part2": sales_MS2.shape[0],
    "Number of columns in Sales_MedicStore_part2": sales_MS2.shape[1],
    "Number of lines in Mapping": mapping.shape[0],
    "Number of columns in Mapping": mapping.shape[1],
    "Number of lines in final dataset": total_sales.shape[0],
    "Number of columns in final dataset": total_sales.shape[1],
}

df_question_1 = pd.DataFrame(
    list(dict_question_1.items()), columns=["Question", "Answer"]
)
df_question_1.to_excel("data/question_1.xlsx")
question_5 = total_sales.describe()
question_5.to_excel("data/question_5.xlsx")
dict_business_analysis = {
    "how many lines are in Sales_MedicStore_part1.csv": sales_MS1.shape[0],
    "how many lines are in Sales_MedicStore_part2.csv": sales_MS2.shape[0],
    "how many lines are in Mapping.xlsx": mapping.shape[0],
    "how many orders do we have": total_sales["Order ID"].nunique(),
    "what is the total sales amount": global_total_sale,
    "What is the total Sales for France": france_total_sale,
    "How much does the total Sales for France represent compare to the total global Sales": ratio_sales_france,
}
df_business_analysis = pd.DataFrame(
    list(dict_business_analysis.items()), columns=["Question", "Answer"]
)
df_business_analysis.to_excel("data/business_analysis.xlsx")
