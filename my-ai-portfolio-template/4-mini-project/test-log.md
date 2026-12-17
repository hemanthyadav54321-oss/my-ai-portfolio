# Product Catalogue Description Writer – Testing Report

**Name:** K Hemanth Yadav  
**Course:** Generative AI Module  
**Application:** Product Catalogue Description Writer

## 1. Testing Objective

The objective is to check whether the application accepts product data, generates AI-based product content and handles invalid inputs correctly.

## 2. Test Cases

| No. | Test Scenario | Expected Result | Actual Result |
|---|---|---|---|
| 1 | Upload valid Product.csv | CSV should be accepted | To be tested |
| 2 | Upload an empty CSV | Application should handle empty data | To be tested |
| 3 | Upload CSV with missing columns | Missing columns should be handled | To be tested |
| 4 | Generate product title | Product title should be generated | To be tested |
| 5 | Generate product description | Description should be generated | To be tested |
| 6 | Generate search keywords | Keywords should be generated | To be tested |
| 7 | Select Premium tone | Premium writing style should be used | To be tested |
| 8 | Select Friendly tone | Friendly writing style should be used | To be tested |
| 9 | Generate multiple product descriptions | Multiple products should be processed | To be tested |
| 10 | Download generated CSV | CSV output should be downloadable | To be tested |

## 3. Testing Procedure

1. Start the Streamlit application.
2. Upload the sample Product.csv file.
3. Check whether product data is displayed.
4. Generate product content.
5. Test the available writing tones.
6. Test bulk generation.
7. Download the generated CSV file.
8. Check how the application handles invalid inputs.

## 4. Testing Results

Update the Actual Result column after running each test.

Record each test as:
- PASS – Expected result achieved.
- FAIL – Expected result not achieved.
- NOT TESTED – Test not performed.

## 5. Conclusion

Testing helps identify application errors and verify whether the main features work correctly. The final test results will be recorded after testing the application.

**Note:** Only mark a test as PASS after verifying the actual application output.
