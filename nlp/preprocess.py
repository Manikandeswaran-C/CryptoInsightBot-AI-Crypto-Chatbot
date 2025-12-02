

import string
import nltk

nltk.download('punkt')

def preprocess_text(text):
    
    text = text.lower()
    
    text = text.translate(str.maketrans('', '', string.punctuation))

    
    tokens = nltk.word_tokenize(text)

    return " ".join(tokens)
