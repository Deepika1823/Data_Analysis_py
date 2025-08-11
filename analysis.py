import pandas as pd
import matplotlib.pyplot as plt


#load csv
df =pd.read_csv("sales.csv")
print(df.head())
print(df.shape)
print(df.info())

#check missing values
print(df.isnull().sum())

#describe
print(df.describe())

#unique
print(df['Product'].unique())

#summarise
sales_by_product = df.groupby("Product")["Sales"].sum()
print(sales_by_product)

#filtering
high_sales = df[df["Sales"] > 500]
print(high_sales)

#bar chart
sales_by_product.plot(kind='bar', color="blue")
plt.title("Total sales by product")
plt.ylabel("sales")
plt.show()

#linechart
df.groupby("Date")["Sales"].sum().plot(kind="line")
plt.title("Sales Over Time")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.show()



