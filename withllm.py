import nltk
import random
import google.generativeai as genai

# Download NLTK data
nltk.download("punkt")

# Set your Gemini API key
genai.configure(api_key="")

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
    return None  # No predefined response found

# Function to get response from Gemini API
def get_gemini_response(user_input):
    try:
        model = genai.GenerativeModel("gemini-1.5-flash")
        response = model.generate_content(user_input)
        return response.text
    except Exception as e:
        return f"Error: {e}"

# Hybrid chatbot loop
def chatbot_gemini():
    print("ChatBot: Hello! Type 'exit' to stop.")
    
    while True:
        user_input = input("You: ").strip().lower()
        
        if user_input in ["exit", "quit"]:
            print("ChatBot: Goodbye!")
            break
        
        # Check for predefined responses first
        response = get_nltk_response(user_input)

        # If no predefined response, use Gemini API
        if response is None:
            response = get_gemini_response(user_input)
        
        print("ChatBot:", response)

# Run chatbot with Gemini
chatbot_gemini()
