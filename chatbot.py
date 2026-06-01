import datetime

print("===== Simple AI Chatbot =====")
print("Type 'bye' to exit")

while True:
    user = input("You: ").lower()

    if user == "hello" or user == "hi":
        bot = "Hello! How can I help you?"

    elif user == "how are you":
        bot = "I am fine. Thank you!"

    elif user == "help":
        bot = "You can ask me about AI, Python, or greetings."

    elif user == "what is ai":
        bot = "Artificial Intelligence is the simulation of human intelligence by machines."

    elif user == "what is python":
        bot = "Python is a popular programming language."

    elif user == "bye":
        bot = "Goodbye!"
        print("Bot:", bot)
        break

    else:
        bot = "Sorry, I don't understand."

    print("Bot:", bot)

    with open("chat_history.txt", "a") as file:
        file.write(
            f"{datetime.datetime.now()} | User: {user} | Bot: {bot}\n"
        )