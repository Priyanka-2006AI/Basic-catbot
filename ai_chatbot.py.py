print("Bot: Hello, how may I help you?")

while True:
    user = input("You: ").lower()

    if "hello" in user or "hi" in user:
        print("Bot: Hello! Nice to meet you 😊")

    elif "help" in user:
        print("Bot: Sure! Tell me what you need help with.")

    elif "python" in user:
        print("Bot: Python is used for AI, Data Science and Web Development 🚀")

    elif "job" in user:
        print("Bot: First build skills, then create a good resume 💼")
    elif "thank you" in user:
        print("Bot:My pleasure!!")
    elif "ai" in user:
        print("Bot:basic python + ML")

    elif user == "bye":
        print("Bot: Goodbye! Have a great day 👋")
        break

    else:
        print("Bot: Sorry, I am still learning 🤖")