from data_loader import load_data
from insights import show_insights
from charts import sales_chart
from utils import welcome

def main():
    welcome()
    df = load_data()
    show_insights(df)
    sales_chart(df)

if __name__ == "__main__":
    main()