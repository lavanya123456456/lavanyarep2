import nltk
from nltk.chat.util import Chat, reflections

# Sample conversations
pairs = [
    [
        r"my name is (.*)",
        ["Hello %1, how are you today?",]
    ],
    [
        r"hi|hey|hello",
        ["Hello", "Hey there",]
    ],
    [
        r"what is your name ?",
        ["I am a chatbot created by you.",]
    ],
    [
        r"how are you ?",
        ["I'm doing good. How about you?",]
    ],
    [
        r"sorry (.*)",
        ["It's alright", "No problem",]
    ],
    [
        r"I am fine",
        ["Great to hear that.", "How can I help you today?",]
    ],
    [
        r"quit",
        ["Bye! Take care.", "Have a great day!",]
    ],
]

# Creating a chatbot
chatbot = Chat(pairs, reflections)

# Function for interacting with the chatbot
def chat():
    print("Hi, I'm the chatbot. Type 'quit' to exit.")
    while True:
        user_input = input("You: ")
        if user_input.lower() == 'quit':
            print("Chatbot: Bye! Take care.")
            break
        else:
            print(f"Chatbot: {chatbot.respond(user_input)}")

if __name__ == "__main__":
    chat()
