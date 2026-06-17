# README.md

# Skill Extraction from Answers

## Overview

The Skill Extraction from Answers project is designed to automatically identify technical skills mentioned in textual responses. The system extracts programming languages, frameworks, libraries, and tools from user-provided answers and returns the extracted skills in JSON format.

This project uses a rule-based approach combined with fuzzy matching to improve extraction accuracy and handle real-world scenarios such as misspellings and technology aliases.

## Objective

* Identify technical skills from textual answers.
* Extract programming languages, frameworks, and tools.
* Handle misspelled skill names.
* Recognize aliases used for technologies.
* Generate structured JSON output.

## Features

* Exact skill matching.
* Alias recognition.
* Misspelling detection using fuzzy matching.
* Duplicate removal.
* Case-insensitive processing.
* JSON output generation.

## Technologies Used

* Python
* json
* re
* difflib

## Project Structure

Skill-Extraction-From-Answers/
│
├── main.py
├── README.md
├── requirements.txt
└── test_cases.txt

## Sample Input

I have experience with Python, React, Docker and Git.

## Sample Output

{
"skills": [
"Docker",
"Git",
"Python",
"React"
]
}

## How to Run

1. Open the project folder.
2. Run the following command:

python main.py

3. Enter the answer when prompted.
4. View the extracted skills displayed in JSON format.

## Future Enhancements

* Integration with machine learning models.
* Named Entity Recognition (NER).
* Support for larger skill repositories.
* API deployment using Flask.


