# A chatbot with no AI at all, just if statements.

print("Hi! I'm RuleBot. Type quit to stop.")
while True:
    message = input("You: ").lower()
    if message == "quit":
        print("Bot: Bye!")
        break
    elif "hello" in message or "hi" in message.split():
        print("Bot: Hello there!")
    elif "lunch" in message:
        print("Bot: Lunch is at 12:30.")
    else:
        print("Bot: I don't understand.")

# TRY IT: ask "When do we eat?" It means the same as lunch, but the bot fails.
# You would need a rule for every sentence in the world. That's why we use AI!
