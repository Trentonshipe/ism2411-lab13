# Lab 13
# Self Reflection Questions
#1. A boolean filter goes through each row and checks wether it meets a condition, true or false. Only the rows that pass get kept. So instead of scrolling through everything yourself, you tell the data to show just the rows you want.
#2. Single brackets return the column on its own, as a Series. Double brackets return that same column but in a table as a one column DataFrame. The difference matters when you want to keep working with it like a table, such as adding more columns. 
#3. The main reason to choose pandas is speed, Excel often is to glitchy since it has to run thousands of rows and keep several filters running at the same time. Pandas handles the same load almost instantly. Pandas is also easer to reuse since you can rerun the same code on a new file instead of redoing it over and over to complete the same type of task. 



#Exercise 1
import pandas as pd

df = pd.read_csv("data/retail_sales.csv")

print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

#Exercise 2
south = df[df["region"] == "South"]

print(len(south))
print(south.head())

#Exercise 3
top5 = df.sort_values("revenue", ascending=False).head(5)
print(top5)

#Exercise 4
big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]

print(len(big_south))
print(big_south.head())

#Exercise 5
df["per_unit"] = df["revenue"] / df["quantity"]

print(df.head())
print(df["per_unit"].mean())

#Exercise 6
print(df["region"].unique())
print(df["region"].value_counts())

#Exercise 7
subset = df[["region", "product", "revenue"]]

print(subset.shape)

#Exercise 8
df.to_csv("data/explored.csv", index=False)