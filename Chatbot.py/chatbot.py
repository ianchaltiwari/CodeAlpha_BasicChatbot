def chatbot():

    print("Welcome to the Chatbot!")
    print("Type 'bye' to exit.")

    while True:

        user_input = input("You: ").lower().strip()

        if user_input == "hello":
            print("Bot: Hi!")

        elif user_input == "how are you":
            print("Bot: I am fine, thank you!")

        elif user_input == "what is your name":
            print("Bot: My name is PyBot.")

        elif user_input == "who created you":
            print("Bot: I was created by Anchal.")

        elif user_input == "what can you do":
            print("Bot: I can answer simple questions.")

        elif user_input == "bye":
            print("Bot: Goodbye!")
            break

        else:
            print("Bot: Sorry, I don't understand.")


chatbot()