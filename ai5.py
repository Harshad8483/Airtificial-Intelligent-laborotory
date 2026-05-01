# ============================================================
# AI Assignment 5: Elementary Chatbot
# ============================================================
# THEORY:
# A chatbot simulates human conversation.
# Types:
#   1. Rule-based : Uses pattern matching (this program)
#   2. ML-based   : Uses NLP models like GPT, BERT
#
# This chatbot uses:
#   - Regex pattern matching
#   - Keyword detection
#   - Simple memory (remembers user name)
#   - Basic math evaluation
# ============================================================

import re
import random
import datetime

# Patterns: list of (regex_pattern, list_of_responses)
patterns = [
    (r'\b(hi|hello|hey|howdy)\b',
     ["Hello! How can I help you?",
      "Hey! What is on your mind?",
      "Hi there! How can I assist you?"]),

    (r'\bhow are you\b',
     ["I am just a bot, but I am doing great! How about you?",
      "All systems running fine! How are you doing?"]),

    (r'\bwhat is your name\b|\bwho are you\b',
     ["I am PyBot, your Python chatbot.",
      "My name is PyBot. What is yours?"]),

    (r'\bwhat time is it\b|\bcurrent time\b',
     [f"Current time: {datetime.datetime.now().strftime('%I:%M %p')}"]),

    (r'\bwhat.*date\b|\btoday.*date\b|\bwhat day\b',
     [f"Today is {datetime.datetime.now().strftime('%A, %B %d, %Y')}"]),

    (r'\bwhat is ai\b|\bartificial intelligence\b',
     ["AI is the simulation of human intelligence in machines.",
      "AI enables machines to learn and make decisions like humans."]),

    (r'\bwhat is a chatbot\b|\bexplain chatbot\b',
     ["A chatbot is a program that simulates conversation with humans.",
      "Chatbots use rules or AI models to respond to user input."]),

    (r'\btell.*joke\b|\bjoke\b',
     ["Why do programmers prefer dark mode? Because light attracts bugs!",
      "Why was the math book sad? It had too many problems!",
      "I told my computer I needed a break. Now it sends me vacation ads."]),

    (r'\bthank(s| you)\b',
     ["You are welcome!", "Happy to help!", "Anytime!"]),

    (r'\b(bye|goodbye|quit|exit)\b',
     ["Goodbye! Have a great day!",
      "See you later!",
      "Bye! Come back anytime."]),

    (r'.*',
     ["I did not understand that. Can you rephrase?",
      "Interesting! Tell me more.",
      "Try asking about AI, time, jokes, or math like '5 + 3'."]),
]

# Evaluate simple math expressions
def try_math(text):
    match = re.search(r'(\d+)\s*([\+\-\*\/])\s*(\d+)', text)
    if match:
        a  = int(match.group(1))
        op = match.group(2)
        b  = int(match.group(3))
        if op == '+': return f"{a} + {b} = {a + b}"
        if op == '-': return f"{a} - {b} = {a - b}"
        if op == '*': return f"{a} * {b} = {a * b}"
        if op == '/' and b != 0: return f"{a} / {b} = {a / b:.2f}"
        if op == '/' and b == 0: return "Error: Cannot divide by zero."
    return None

# Memory: store user name
user_name = ["friend"]

def get_response(user_input):
    text = user_input.lower().strip()

    # Remember user name
    match = re.search(r'my name is (\w+)', text)
    if match:
        user_name[0] = match.group(1).capitalize()
        return f"Nice to meet you, {user_name[0]}!"

    # Recall user name
    if re.search(r'do you remember my name|what is my name', text):
        return f"Your name is {user_name[0]}."

    # Math
    result = try_math(text)
    if result:
        return result

    # Pattern matching
    for pattern, responses in patterns:
        if re.search(pattern, text):
            return random.choice(responses)

    return "I am not sure how to respond. Try asking something else."

# ======================== MAIN ==============================
if __name__ == "__main__":
    print("=" * 45)
    print("         Welcome to PyBot")
    print("   Type 'bye' or 'quit' to exit")
    print("=" * 45)

    while True:
        try:
            user_input = input("\nYou   : ").strip()
            if not user_input:
                continue
            response = get_response(user_input)
            print("PyBot :", response)
            if re.search(r'\b(bye|goodbye|quit|exit)\b', user_input.lower()):
                break
        except KeyboardInterrupt:
            print("\nPyBot : Goodbye!")
            break