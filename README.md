College FAQ Chatbot 
A beginner-friendly FAQ chatbot built with Python. It preprocesses text using NLTK, converts FAQ questions into TF-IDF vectors, and uses cosine similarity to find the closest matching question.

Features
A small collection of college-related FAQs stored in faqs.json
Text preprocessing with NLTK (lowercasing, punctuation removal, stopword removal)
TF-IDF text vectorization
Cosine similarity for matching a user's question
A simple Gradio chat-style interface
A fallback response when no FAQ is a close match
Files
app.py — chatbot logic and user interface
faqs.json — FAQ questions and answers
requirements.txt — Python dependencies
Run the project
GitHub stores the project files; it does not run this Python app by itself.

Download or clone this repository to a computer, or open it in a Python environment that supports installing packages.

Install dependencies:

pip install -r requirements.txt
Run the app:

python app.py
Open the local Gradio link shown in the terminal.

Add or edit FAQs
Open faqs.json and add another item inside the faqs list using this format:

{
  "question": "Your question here?",
  "answer": "Your answer here."
}
Keep the JSON commas and quotation marks valid.

How matching works
NLTK preprocessing cleans the FAQ questions and user question.
TF-IDF converts the cleaned questions into numerical vectors.
Cosine similarity compares the user's question with the FAQ questions.
The chatbot returns the answer for the highest-scoring match if it passes the similarity threshold.
Note
The FAQ answers are sample content. Replace them with accurate information for the college, product, or topic you choose.
