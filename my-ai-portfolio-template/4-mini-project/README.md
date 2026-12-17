# Product Catalogue Description Writer

## 1. Project Overview

The Product Catalogue Description Writer is an AI-powered application developed using Python, Streamlit, Pandas and the Groq API.

The application helps users generate product titles, descriptions and search keywords from product catalogue information.

## 2. Problem Statement

Writing product descriptions manually for a large product catalogue can take significant time.

This project uses Generative AI to automate product content creation and improve productivity.

## 3. Technologies Used

- Python
- Streamlit
- Pandas
- Groq API
- Generative AI
- CSV

## 4. Main Features

- Upload and process product catalogue CSV files.
- Generate product titles.
- Generate product descriptions.
- Generate relevant search keywords.
- Choose different writing tones, including Premium and Friendly.
- Generate descriptions for multiple products.
- Download generated product information as a CSV file.

## 5. Project Files

| File | Description |
|---|---|
| app.py | Main Streamlit application |
| Product.csv | Sample product dataset |
| requirements.txt | Required Python packages |
| .gitignore | Files excluded from Git tracking |

## 6. Installation Instructions

Clone the repository:

```bash
git clone https://github.com/hemanthyadav54321-oss/my-ai-portfolio.git
```

Open the mini-project folder:

```bash
cd my-ai-portfolio/my-ai-portfolio-template/4-mini-project
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## 7. API Configuration

The application uses the Groq API.

Create an API key through the official Groq platform and configure it securely using Streamlit secrets or environment variables.

Never upload your private API key to GitHub.

## 8. Run the Application

Execute:

```bash
streamlit run app.py
```

The application will open in your browser.

## 9. Expected Output

The application takes product attributes as input and generates:

- Product title
- Product description
- Search keywords

Generated content should be reviewed before being used in a real product catalogue.

## 10. Learning Outcomes

Through this project, I learned:

- How to build an application using Streamlit.
- How to process CSV data using Pandas.
- How to integrate a Generative AI API.
- How to write prompts for product description generation.
- How to use AI to automate repetitive business tasks.

## 11. Future Improvements

- Improve input validation.
- Add more writing styles.
- Improve error handling.
- Add more testing scenarios.
- Improve the user interface.

## 12. Project Repository

[My GitHub AI Portfolio](https://github.com/hemanthyadav54321-oss/my-ai-portfolio)
