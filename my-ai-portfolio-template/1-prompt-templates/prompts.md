# PROMPT ENGINEERING PORTFOLIO
**Name:** Hemanth Yadav  
**Course:** Generative AI Module

This document contains five examples of prompt engineering. Each example compares a basic prompt with an improved prompt.

---

## PROMPT 1: Product Description Generator

**Objective:** Generate professional product descriptions for an online store.

### Before Prompt
Write a description for a cotton T-shirt.

### After Prompt (Improved)
You are an e-commerce product copywriter. Write a professional product description using only the following attributes.

Product: Cotton T-shirt  
Brand: Urban Style  
Material: Cotton  
Color: Black  
Size: Large  
Price: ₹599  
Features: Breathable fabric; comfortable fit; casual wear.

Requirements:
- Write 60–90 words.
- Use a friendly and professional tone.
- Do not invent product features.
- Include a suitable product title of maximum 70 characters.
- Generate exactly five search keywords.

### Before Result (Illustrative Example)
A cotton T-shirt that is comfortable and stylish. It is suitable for everyday use.

### After Result (Illustrative Example)
**Title:** Urban Style Black Cotton T-shirt

Enjoy everyday comfort with the Urban Style black cotton T-shirt. Made from cotton material, this T-shirt offers a comfortable fit for casual wear. Its breathable fabric makes it suitable for everyday styling. Available in Large size, it provides a simple and versatile option for casual outfits.

**Keywords:** Cotton T-shirt, Black T-shirt, Casual Wear, Urban Style, Large T-shirt.

**Score:** Before: ___/10 | After: ___/10

---

## PROMPT 2: Text Summarization

**Objective:** Convert long information into a short and understandable summary.

### Before Prompt
Summarize artificial intelligence.

### After Prompt (Improved)
Act as a professional content summarizer.

Topic: Artificial Intelligence.

Write a summary using simple English.

Requirements:
- Keep the summary between 100 and 120 words.
- Include the meaning of AI.
- Explain three important applications.
- Mention one benefit and one limitation.
- Use short, clear sentences.
- Do not add unsupported facts.

### Before Result (Illustrative Example)
Artificial intelligence is technology that allows computers to perform tasks that normally require human intelligence.

### After Result (Illustrative Example)
Artificial Intelligence (AI) is a technology that enables computers to perform tasks that usually require human intelligence. It is used in healthcare, education and transportation. In healthcare, AI can help analyze medical information. In education, it can support personalized learning. In transportation, it can assist navigation systems. AI can improve efficiency and save time. However, AI may produce incorrect information and requires human supervision. Responsible use and verification are important when working with AI systems.

**Score:** Before: ___/10 | After: ___/10

---

## PROMPT 3: Professional Email Writer

**Objective:** Generate a professional email.

### Before Prompt
Write an email to my trainer asking for project submission time.

### After Prompt (Improved)
Act as a professional email writing assistant.

Write an email to a training instructor requesting an extension for a project submission.

Requirements:
- Include a suitable subject line.
- Use polite and professional language.
- Explain that I need additional time to complete and verify my project.
- Request a reasonable extension without inventing a specific date.
- Keep the email under 150 words.
- End with a professional closing.

### Before Result (Illustrative Example)
Hello sir, I need more time to submit my project. Please give me some extra time.

### After Result (Illustrative Example)
**Subject: Request for Project Submission Extension**

Dear Sir,

I hope you are doing well.

I am writing to request some additional time to complete and verify my project submission. I want to ensure that all the required components are properly completed before submitting my work.

I kindly request you to consider providing an extension.

Thank you for your understanding.

Regards,  
Hemanth Yadav

**Score:** Before: ___/10 | After: ___/10

---

## PROMPT 4: Python Coding Assistant

**Objective:** Generate and understand Python code.

### Before Prompt
Write Python code to find the largest number.

### After Prompt (Improved)
Act as an experienced Python programming tutor.

Write a Python program to find the largest number in a list.

Requirements:
- Use Python.
- Use a simple list of five numbers.
- Explain the logic step by step.
- Include comments in the code.
- Show the output.
- Handle an empty list safely.
- Keep the explanation beginner-friendly.

### Before Result (Illustrative Example)
```python
numbers = [10, 20, 30]
print(max(numbers))
```

Output:
```text
30
```

### After Result (Illustrative Example)
```python
def find_largest(numbers):
    if not numbers:
        return None

    largest = numbers[0]

    for number in numbers:
        if number > largest:
            largest = number

    return largest


numbers = [10, 25, 15, 40, 30]

result = find_largest(numbers)

print("Largest number:", result)
```

Output:
```text
Largest number: 40
```

Explanation: The program checks each number and updates the largest value whenever it finds a bigger number. It also handles an empty list.

**Score:** Before: ___/10 | After: ___/10

---

## PROMPT 5: Presentation Outline Generator

**Objective:** Create a structured presentation outline.

### Before Prompt
Make a presentation about Generative AI.

### After Prompt (Improved)
Act as a professional presentation planner.

Create a presentation outline on the topic "Generative Artificial Intelligence".

Requirements:
- Create exactly 8 slides.
- Provide a title for each slide.
- Include 3–4 bullet points per slide.
- Start with an introduction.
- Explain how Generative AI works at a high level.
- Include applications, advantages and limitations.
- Include real-world examples without inventing statistics.
- Finish with a conclusion.
- Use simple English suitable for college students.

### Before Result (Illustrative Example)
Generative AI is a technology that creates new content. It is used in writing, images and coding.

### After Result (Illustrative Example)

1. **Introduction to Generative AI**
   - Meaning of Generative AI
   - Basic overview
   - Importance of AI

2. **How Generative AI Works**
   - Machine learning models
   - Training data
   - Generating new content

3. **Types of Generative AI**
   - Text generation
   - Image generation
   - Audio and video generation

4. **Applications**
   - Education
   - Healthcare
   - Software development

5. **Popular AI Tools**
   - ChatGPT
   - Image generation tools
   - AI coding assistants

6. **Advantages**
   - Saves time
   - Supports creativity
   - Helps automate tasks

7. **Limitations**
   - Incorrect outputs
   - Bias in generated content
   - Need for human verification

8. **Conclusion**
   - Importance of Generative AI
   - Responsible AI usage
   - Future opportunities

**Score:** Before: ___/10 | After: ___/10

---

## FINAL COMPARISON

| Prompt | Before Score | After Score |
|---|---:|---:|
| Product Description | ___/10 | ___/10 |
| Summarization | ___/10 | ___/10 |
| Email Writing | ___/10 | ___/10 |
| Python Coding | ___/10 | ___/10 |
| Presentation | ___/10 | ___/10 |

## What I Learned

Through these five prompt engineering examples, I learned that clear instructions, context, constraints and output formats improve the usefulness of AI responses.

Basic prompts often produce general answers, while improved prompts provide more specific instructions and structured outputs.

**Conclusion:** Prompt engineering helps generate more relevant, accurate and organized AI responses.
