def show_insights(df):
    print("Total Sales:", df["Sales"].sum())
    print("Average Sales:", df["Sales"].mean())
    print("Maximum Profit:", df["Profit"].max())
    print("Minimum Profit:", df["Profit"].min())