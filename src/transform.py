
def transform_data(data):

    print("Starting data transformation...")

    # Remove duplicate records
    data = data.drop_duplicates()

    # Remove records with missing values
    data = data.dropna()

    # Remove invalid quantities and prices
    data = data[
        (data["quantity"] > 0) &
        (data["price"] > 0)
    ]

    # Calculate total amount
    data["total_amount"] = (
        data["quantity"] * data["price"]
    )

    print("Data transformation completed!")

    return data
