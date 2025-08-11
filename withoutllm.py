import nltk
import random

# Download NLTK data
nltk.download("punkt")

# Define predefined responses
responses = {
    "hello": ["Hi there!", "Hello!", "Hey! How can I help you?"],
    "how are you": ["I'm good, thank you!", "I'm just a bot, but I'm doing fine!"],
    "what is your name": ["I'm ChatBot, your assistant.", "You can call me SmartBot!"],
    "bye": ["Goodbye!", "See you later!", "Take care!"],
}

# Function to get predefined response
def get_nltk_response(user_input):
    user_input = user_input.lower()
    for key in responses:
        if key in user_input:
            return random.choice(responses[key])
    return "I'm not sure how to respond to that."

# Simple chatbot loop
def chatbot_nltk():
    print("ChatBot: Hello! Type 'exit' to stop.")
    
    while True:
        user_input = input("You: ").strip().lower()
        
        if user_input in ["exit", "quit"]:
            print("ChatBot: Goodbye!")
            break
        
        response = get_nltk_response(user_input)
        print("ChatBot:", response)

# Run chatbot without Gemini
chatbot_nltk()
