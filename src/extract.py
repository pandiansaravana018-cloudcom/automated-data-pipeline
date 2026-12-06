
import pandas as pd

def extract_data():

    file_path = "data/raw_data.csv"

    data = pd.read_csv(file_path)

    print("Data extracted successfully!")

    print(data)

    return data
