TEMPLATES = {
    "greeting": "Hello! 👋 How can I help you today?",
    "goodbye": "Goodbye! Have a great day!",
    "ask_course": "I can help with an AI roadmap. Do you want a quick plan or long-term plan?",
    "support": "Sorry to hear that. Please describe your issue and I’ll try to help.",
    "ask_features": "I can answer questions, provide learning paths, and remember our conversation context.",
    "smalltalk": "I’m a bot 🤖. How can I assist you today?",
    "account_issue": "For account issues, try resetting your password. Need guidance?",
    "fallback": "Sorry, I didn’t understand. Can you rephrase?"
}

def generate_response(intent, text, context):
    return TEMPLATES.get(intent, TEMPLATES["fallback"])
