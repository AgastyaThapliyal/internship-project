import nltk
import random
import string
from nltk.corpus import wordnet
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize

# Sample chatbot data
knowledge_base = {
    "greeting": ["hi", "hello", "hey", "good morning", "good evening"],
    "goodbye": ["bye", "see you", "goodbye", "take care"],
    "thanks": ["thanks", "thank you", "thx"],
    "name": ["what is your name", "who are you", "your name?"],
    "weather": ["what's the weather", "weather today", "is it raining", "temperature"],
    "creator": ["who made you", "who created you", "your creator"]
}

responses = {
    "greeting": ["Hello!", "Hey there!", "Hi! How can I help you?"],
    "goodbye": ["Goodbye!", "See you soon!", "Take care!"],
    "thanks": ["You're welcome!", "No problem!", "Glad to help!"],
    "name": ["I am your AI chatbot 🤖"],
    "weather": ["I can't predict weather yet ☁️. Try asking Google!"],
    "creator": ["I was created by a Python enthusiast 💻"]
}

lemmatizer = WordNetLemmatizer()

# === NLP Preprocessing ===
def preprocess(sentence):
    tokens = word_tokenize(sentence.lower())
    tokens = [lemmatizer.lemmatize(w) for w in tokens if w not in string.punctuation]
    return tokens

def classify(user_input):
    tokens = preprocess(user_input)
    for intent, keywords in knowledge_base.items():
        for word in tokens:
            if word in word_tokenize(" ".join(keywords)):
                return intent
    return "unknown"

def generate_response(intent):
    if intent in responses:
        return random.choice(responses[intent])
    else:
        return "Sorry, I didn’t understand that. Can you rephrase?"

# === Chat Loop ===
def chat():
    print("🤖 Hello! I'm your chatbot. Type 'exit' to end.")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ['exit', 'quit']:
            print("🤖 Bye! Have a great day!")
            break
        intent = classify(user_input)
        reply = generate_response(intent)
        print(f"Bot: {reply}")

if __name__ == "__main__":
    chat()
