import pandas as pd

def load_data():
    df = pd.read_csv("E-commerce_Dataset_Analysis.csv")
    df = df.loc[:, ~df.columns.str.contains("^Unnamed")]
    return df