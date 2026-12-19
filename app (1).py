import json
import re
from pathlib import Path

import gradio as gr
import nltk
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Download the small NLTK stopwords dataset the first time the app runs.
nltk.download("stopwords", quiet=True)
STOP_WORDS = set(stopwords.words("english"))

FAQ_FILE = Path(__file__).with_name("faqs.json")
SIMILARITY_THRESHOLD = 0.15


def preprocess(text):
    """Lowercase text, remove punctuation, and remove common stopwords."""
    text = text.lower()
    words = re.findall(r"[a-z0-9']+", text)
    cleaned_words = [word for word in words if word not in STOP_WORDS]
    return " ".join(cleaned_words)


def load_faqs():
    with open(FAQ_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)
    return data["faqs"]


faqs = load_faqs()
faq_questions = [item["question"] for item in faqs]
processed_questions = [preprocess(question) for question in faq_questions]

# TF-IDF converts text into numbers so that questions can be compared.
vectorizer = TfidfVectorizer()
faq_vectors = vectorizer.fit_transform(processed_questions)


def get_answer(user_question):
    if not user_question or not user_question.strip():
        return "Please type a question."

    cleaned_question = preprocess(user_question)
    user_vector = vectorizer.transform([cleaned_question])

    scores = cosine_similarity(user_vector, faq_vectors)[0]
    best_index = scores.argmax()
    best_score = float(scores[best_index])

    if best_score < SIMILARITY_THRESHOLD:
        return (
            "Sorry, I couldn't find a close match in my FAQ list. "
            "Please try asking in a different way."
        )

    return faqs[best_index]["answer"]


demo = gr.Interface(
    fn=get_answer,
    inputs=gr.Textbox(
        lines=2,
        placeholder="Example: How can I apply for admission?",
        label="Ask your question",
    ),
    outputs=gr.Textbox(label="Chatbot answer"),
    title="College FAQ Chatbot",
    description=(
        "Ask a question about college admissions, courses, fees, "
        "hostel facilities, library, or examinations."
    ),
    examples=[
        ["How can I apply for admission?"],
        ["What courses are available?"],
        ["Is hostel accommodation available?"],
        ["What are the library timings?"],
    ],
)

if __name__ == "__main__":
    demo.launch()
