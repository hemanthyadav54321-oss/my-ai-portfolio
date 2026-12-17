# AI Coding Portfolio

**Name:** K Hemanth Yadav  
**Course:** Generative AI Module  
**Topic:** AI-Assisted Python Programming

## 1. Introduction

This section demonstrates how Generative AI can assist with Python programming, code development, debugging and problem-solving.

## 2. Project Overview

The project focuses on validating product catalogue data using Python and Pandas.

The program checks whether the product dataset contains the required columns and whether the dataset is empty.

## 3. Technologies Used

- Python
- Pandas
- Generative AI (ChatGPT)
- GitHub

## 4. Files Included

| File | Description |
|---|---|
| code-example.py | Python program for product data validation |
| bug-fix.md | Documentation of an identified bug and its correction |
| README.md | Project documentation |

## 5. Main Features

- Checks whether the product dataset is empty.
- Validates required product columns.
- Identifies missing columns.
- Displays validation messages.
- Uses sample product information for testing.

## 6. How to Run the Code

### Step 1: Install Python

Install Python on your computer.

### Step 2: Install Pandas

Open Command Prompt and execute:

```bash
pip install pandas
```

### Step 3: Run the Program

Navigate to the project folder and execute:

```bash
python code-example.py
```

### Step 4: View the Output

The program displays whether product data validation was successful and shows the sample product information.

## 7. Bug Identification and Fixing

During this exercise, an issue was identified in an initial validation function.

The function checked for missing columns but did not check whether the dataset was empty.

The issue was corrected by adding an empty dataset validation using:

```python
if data.empty:
    return False, "Dataset is empty."
```

This ensures that empty datasets are rejected.

More details are available in `bug-fix.md`.

## 8. Testing

The following scenarios are included for testing:

1. Empty product dataset.
2. Dataset with missing columns.
3. Valid dataset containing product information.

Expected results are documented in the bug-fix report.

## 9. Role of Generative AI

ChatGPT was used as an AI coding assistant to help develop the Python example, understand the validation logic and document the bug-fixing process.

All generated code should be reviewed and tested before use.

## 10. Learning Outcomes

Through this activity, I learned:

- How AI can support Python programming.
- How to validate datasets using Pandas.
- How to identify and correct programming errors.
- How to test Python programs.
- How to document coding projects using GitHub.

## 11. Conclusion

This exercise helped me understand how Generative AI can support software
