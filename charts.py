import matplotlib.pyplot as plt

def sales_chart(df):
    category_sales = df.groupby("Category")["Sales"].sum()

    plt.figure(figsize=(8,5))
    category_sales.plot(kind="bar")
    plt.title("Category Wise Sales")
    plt.xlabel("Category")
    plt.ylabel("Sales")
    plt.show()