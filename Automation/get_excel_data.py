import pandas as pd

def get_excel_data():
    file_path = "data1.xlsx"

    # Read Excel
    df = pd.read_excel(file_path, nrows=500)

    print("Excel data:")
    print(df)

    # Remove extra spaces from column names
    df.columns = df.columns.str.strip()

    # Get name column
    data = df["Borrower Name"].tolist()

    return data