# nlp/intent_classifier.py

import json
import string
import nltk
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

nltk.download('punkt')

with open("nlp/training_data.json") as f:
    data = json.load(f)

intents = data["intents"]


corpus = []
tags = []

for intent in intents:
    for pattern in intent["patterns"]:
        cleaned = pattern.lower().translate(str.maketrans("", "", string.punctuation))
        corpus.append(cleaned)
        tags.append(intent["tag"])


vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(corpus)


def preprocess_text(text):
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))
    return text


def classify_intent(user_input):
    user_input = preprocess_text(user_input)
    input_vec = vectorizer.transform([user_input])
    similarity = cosine_similarity(input_vec, X)
    best_match = np.argmax(similarity)
    confidence = similarity[0][best_match]

    if confidence < 0.25:  
        return "unknown"
    
    return tags[best_match]
