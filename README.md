# AI Email Classifier & Auto Reply Assistant

## Overview

This project is a simple AI-powered email analysis tool built using Python and Streamlit.

The application analyzes incoming emails/messages, classifies them into categories, determines their priority level, calculates a confidence score, generates a suggested reply, and stores the analysis history for future review.

The goal of the project is to demonstrate how AI and automation can be used to reduce manual workload and improve response efficiency.

---

## Features

### Email Classification

The system classifies messages into the following categories:

- Complaint
- Technical Issue
- Meeting
- Request
- General Inquiry

### Priority Detection

Each email is assigned a priority level:

- High
- Medium
- Low

### Confidence Score

The system calculates a confidence score based on the number of detected keywords.

### Auto Reply Generation

A suggested reply is automatically generated based on the detected category.

### Analysis History

Every analysis is stored in a CSV file for future reference.

### Dashboard

The Streamlit dashboard includes:

- Email input form
- Classification results
- Suggested replies
- Analysis history table
- Category filters
- Priority filters
- Interactive charts
- CSV export
- History reset functionality

---

## Technologies Used

### Backend

- Python 3

### Libraries

- Streamlit
- Pandas
- CSV
- Datetime

---

## Project Structure

```text
email_classifier/
│
├── app.py
├── email_classifier.py
├── analysis_history.csv
├── README.md
└── venv/
```

---

## How It Works

### Step 1

The user enters an email or message.

### Step 2

The system searches for predefined keywords.

Example:

```text
"damaged"
"refund"
"angry"
```

### Step 3

The message is classified into the most relevant category.

### Step 4

A priority level and confidence score are assigned.

### Step 5

A suggested response is generated.

### Step 6

The analysis is saved to the history file.

### Step 7

Results are displayed on the dashboard.

---

## Example

### Input

```text
Hello,

I am angry because my order arrived damaged and I would like a refund.
```

### Output

```text
Category: Complaint
Priority: High
Confidence: High

Detected Keywords:
- angry
- damaged
- refund

Suggested Reply:
We are sorry for the inconvenience. We will investigate the issue and get back to you shortly.
```

---

## Future Improvements

### Machine Learning Classification

Replace keyword matching with a machine learning model trained on labeled email datasets.

### Large Language Models (LLMs)

Integrate AI models such as:

- GPT
- Llama
- Mistral

for more accurate classification and reply generation.

### Email Integration

Connect directly to:

- Gmail
- Outlook

to analyze incoming emails automatically.

### Database Storage

Replace CSV storage with:

- SQLite
- PostgreSQL

for improved scalability.

### Sentiment Analysis

Determine customer sentiment:

- Positive
- Neutral
- Negative

and adjust priorities accordingly.

---
