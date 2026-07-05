def chatbot():

    print("=" * 40)
    print("🤖 AI FRIEND CHATBOT")
    print("=" * 40)
    print("Type 'bye' to exit")
    print()

    while True:

        user = input("You: ").lower()

        if user == "hello":
            print("Bot: Hi! Nice to meet you.")

        elif user == "how are you":
            print("Bot: I'm doing great. Thanks for asking!")

        elif user == "your name":
            print("Bot: My name is AI Friend Bot.")

        elif user == "who made you":
            print("Bot: I was created by Vaibhav using Python.")

        elif user == "python":
            print("Bot: Python is a powerful programming language.")

        elif user == "bye":
            print("Bot: Goodbye! Have a great day.")
            break

        else:
            print("Bot: Sorry, I don't understand that.")

chatbot()