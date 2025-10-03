# Python Developer Internship - Task 8: Rule-based Chatbot

def chatbot():
    print(" Chatbot: Hello! I am your simple chatbot. Type 'bye' to exit.")

    while True:
        user_input = input("You: ").lower()

        if user_input == "hi" or user_input == "hello":
            print(" Chatbot: Hello! How are you?")
        elif "how are you" in user_input:
            print(" Chatbot: I'm just code, but I'm doing great! How about you?")
        elif "your name" in user_input:
            print(" Chatbot: I am a simple chatbot created in Python.")
        elif "bye" in user_input:
            print(" Chatbot: Goodbye! Have a great day.")
            break
        else:
            print(" Chatbot: Sorry, I didn't understand that. Can you rephrase?")

if __name__ == "__main__":
    chatbot()
