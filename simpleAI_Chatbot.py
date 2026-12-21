
# Simple AI Chatbot

print("Welcome to AI Chatbot!")
print("Type 'bye' to exit.")

while True:

    user = input("\nYou: ").lower()

    if user == "hello":
        print("AI: Hello! How can I help you?")

    elif user == "hi":
        print("AI: Hi! Nice to meet you.")

    elif user == "how are you":
        print("AI: I am fine. Thank you!")

    elif user == "what is ai":
        print("AI: AI stands for Artificial Intelligence.")

    elif user == "what is python":
        print("AI: Python is a programming language.")

    elif user == "who are you":
        print("AI: I am a simple Python AI chatbot.")

    elif user == "bye":
        print("AI: Goodbye! Have a nice day.")
        break

    else:
        print("AI: Sorry, I don't understand that.")
