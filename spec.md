# AI Quiz Generator

## Project Overview

AI Quiz Generator is a Streamlit-based web application that converts PowerPoint presentations into interactive multiple-choice quizzes using Large Language Models (LLMs).

Users upload a PPTX file, select the number of questions and difficulty level, and the application automatically generates a quiz based on the presentation content.

After completing the quiz, users receive:

* Final score
* Percentage score
* Correct answers
* Incorrect answers
* AI-generated explanations

---

# Problem Statement

Creating quizzes from educational material is time-consuming.

Educators often have PowerPoint presentations but must manually create assessment questions.

This application automates that process by using AI to generate high-quality MCQs directly from presentation content.

---

# Objectives

The system must:

1. Accept PPTX files.
2. Extract slide text.
3. Allow users to choose:

   * Number of Questions (5–30)
   * Difficulty Level
4. Generate AI-powered MCQs.
5. Conduct an interactive quiz.
6. Calculate scores.
7. Display detailed feedback.

---

# Functional Requirements

## FR-01 PPT Upload

Users can upload a PPTX file.

Validation:

* Only .pptx files allowed.
* Maximum file size 50 MB.

---

## FR-02 PPT Processing

Extract:

* Slide Number
* Slide Title
* Slide Content

Display:

* Slide Count
* Content Preview

---

## FR-03 Quiz Configuration

User selects:

* Number of Questions
* Difficulty Level

Difficulty values:

* Simple
* Medium
* Complex

---

## FR-04 AI Quiz Generation

Generate MCQs using an LLM.

Each MCQ contains:

* Question
* Four Options
* One Correct Answer
* Explanation

Questions must be based only on PPT content.

---

## FR-05 Interactive Quiz

Features:

* One question at a time
* Previous button
* Next button
* Progress indicator
* Submit button

---

## FR-06 Scoring

After submission:

Calculate:

score = correct_answers / total_questions

Display:

* Score
* Percentage
* Correct Count
* Incorrect Count

---

## FR-07 Feedback

For every question display:

* User Answer
* Correct Answer
* Explanation

---

# Non Functional Requirements

## Performance

Quiz generation should complete within 30 seconds.

## Usability

Simple interface suitable for students and educators.

## Reliability

Handle invalid PPT files gracefully.

## Maintainability

Use modular architecture.

---

# Tech Stack

Frontend:

* Streamlit

Backend:

* Python

LLM:

* OpenRouter

Model:

* anthropic/claude-opus-4.8

Libraries:

* streamlit
* python-pptx
* openai
* python-dotenv
* json
* pandas

---

# OpenRouter Configuration

API Base URL:

https://openrouter.ai/api/v1

Environment Variable:

OPENROUTER_API_KEY

Stored in:

.env

Example:

OPENROUTER_API_KEY=your_key_here

---

# LLM Prompt Requirements

Generate exactly N questions.

Difficulty Modes:

Simple:

* Recall-based

Medium:

* Concept understanding

Complex:

* Reasoning and application

Return JSON only.

Required JSON format:

{
"questions": [
{
"question": "",
"options": [
"",
"",
"",
""
],
"correct_answer": "",
"explanation": ""
}
]
}

---

# Application Flow

Step 1:
Upload PPT

Step 2:
Extract text

Step 3:
Preview extracted content

Step 4:
Choose settings

Step 5:
Generate quiz

Step 6:
Answer questions

Step 7:
Submit

Step 8:
View results

---

# Project Structure

project/

├── app.py

├── requirements.txt

├── .env

├── .gitignore

├── utils/
│   ├── ppt_parser.py
│   ├── openrouter_client.py
│   ├── quiz_generator.py
│   └── scoring.py

├── components/
│   ├── upload_page.py
│   ├── quiz_page.py
│   └── results_page.py

└── README.md

---

# Success Criteria

The application successfully:

* Reads PPT files.
* Extracts content.
* Generates AI quizzes.
* Conducts interactive assessments.
* Calculates accurate scores.
* Provides detailed explanations.
