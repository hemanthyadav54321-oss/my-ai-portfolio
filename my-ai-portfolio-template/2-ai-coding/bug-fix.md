# AI Coding – Bug Found and Fixed

**Name:** K Hemanth Yadav  
**Course:** Generative AI Module  
**Project:** Product Data Validation

## 1. Objective

The objective of this exercise was to use AI assistance to develop Python code for validating product catalogue data before processing it.

## 2. Bug Identified

During code testing, an issue was identified in an initial version of the validation function.

The function checked whether required columns existed, but it did not check whether the uploaded DataFrame was empty.

As a result, an empty dataset could incorrectly pass the column validation if its column headers were present.

## 3. Buggy Code

```python
def validate_products(data):
    required_columns = ["product_id", "brand", "price"]

    missing_columns = [
        col for col in required_columns
        if col not in data.columns
    ]

    if missing_columns:
        return False

    return True
```

## 4. Corrected Code

```python
def validate_products(data):
    required_columns = ["product_id", "brand", "price"]

    if data.empty:
        return False, "Dataset is empty."

    missing_columns = [
        col for col in required_columns
        if col not in data.columns
    ]

    if missing_columns:
        return False, f"Missing columns: {missing_columns}"

    return True, "Validation successful."
```

## 5. Explanation of the Fix

I added an empty-dataset check using `data.empty` before checking the required columns.

This ensures that an empty DataFrame is rejected with a clear error message.

## 6. Testing

| Test Case | Expected Result |
|---|---|
| Empty DataFrame with headers | Fail |
| DataFrame missing required columns | Fail |
| DataFrame with all required columns and product rows | Pass |

## 7. Learning Outcome

I learned that AI-generated code should always be tested rather than accepted without checking.

I also learned how to identify a validation issue, understand its cause, improve the Python function and test different inputs.

**Note:** The buggy and corrected examples above demonstrate the issue. Run all three test cases before marking the fix as tested.
