# Product Catalogue Description Writer

## Live Demo

🚀 **Streamlit App:**&#x20;

[my-ai-portfolio ∙ main ∙ my-ai-portfolio-template/4-mini-project/app.py](https://my-ai-portfolio-hemant.streamlit.app/)  

## GitHub Repository

[https://github.com/hemanthyadav54321-oss/my-ai-portfolio.git](https://github.com/hemanthyadav54321-oss/my-ai-portfolio.git)

## Project Overview

Product Catalogue Description Writer is an AI-powered application that helps users create product descriptions and search keywords from product information.

The application uses Python, Streamlit, Pandas, and the Groq API to generate product content.

## Features

- Upload product data using a CSV file.
- Generate AI-powered product titles.
- Generate product descriptions of approximately 60–90 words.
- Generate five search keywords for each product.
- Choose between Premium and Friendly writing tones.
- Generate descriptions for multiple products.
- Chat with an AI assistant about a selected product.
- Download generated product data as a CSV file.
- Validate uploaded product data.

## Technologies Used

- Python
- Streamlit
- Pandas
- Groq API
- Generative AI
- CSV

## Project Structure

```text
4-mini-project/
│
├── app.py
├── Product.csv
├── requirements.txt
├── README.md
├── .gitignore
└── .env
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/hemanthyadav54321-oss/my-ai-portfolio.git
```

### 2. Open the mini-project folder

```bash
cd my-ai-portfolio/my-ai-portfolio-template/4-mini-project
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure your Groq API key

Create a `.env` file in the project folder and add:

```text
GROQ_API_KEY=your_groq_api_key
```

Keep your API key private. Never upload the `.env` file to GitHub.

### 5. Run the application

```bash
streamlit run app.py
```

The application will open locally in your browser.

## Dataset

The project uses `Product.csv` as its sample product dataset. Users can also upload their own CSV file.

## Expected Output

The application generates:

- Product titles
- Product descriptions
- Search keywords
- Downloadable CSV results

## Learning Outcomes

Through this project, I learned:

- How to use AI APIs in a Python application.
- How to build interactive applications using Streamlit.
- How to process CSV files using Pandas.
- How to write effective AI prompts.
- How to validate inputs and handle errors.
- How to develop an AI-powered mini-project.

## Future Improvements

- Add missing product attribute warnings.
- Improve product information accuracy checks.
- Add more writing tones.
- Improve the user interface.
- Add more product categories.

## Author

**K Hemanth Yadav**

Generative AI Mini Project
