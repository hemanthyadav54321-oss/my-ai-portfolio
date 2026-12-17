
# AI Coding Portfolio
# Name: K Hemanth Yadav
# Project: Product Data Validation

import pandas as pd


def validate_products(data):
    """Validate product data before processing."""

    required_columns = [
        "product_id",
        "category",
        "brand",
        "material",
        "color",
        "size",
        "price",
        "features"
    ]

    # Check whether the dataset is empty
    if data.empty:
        return False, "The uploaded dataset is empty."

    # Check whether required columns are available
    missing_columns = [
        column for column in required_columns
        if column not in data.columns
    ]

    if missing_columns:
        return False, f"Missing columns: {missing_columns}"

    return True, "Product dataset validation successful."


# Sample product data
products = pd.DataFrame({
    "product_id": ["P101", "P102"],
    "category": ["Shirt", "Shoes"],
    "brand": ["Urban Style", "Sport Max"],
    "material": ["Cotton", "Leather"],
    "color": ["Black", "White"],
    "size": ["Large", "9"],
    "price": [599, 1999],
    "features": [
        "Breathable fabric; Comfortable fit",
        "Durable material; Lightweight"
    ]
})

# Validate the dataset
is_valid, message = validate_products(products)

print(message)

if is_valid:
    print("\nProduct Data:")
    print(products)
