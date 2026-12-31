# Every call sends the whole chat again, so the input keeps growing.
questions = ["Hi!", "What is an otter?", "Where do they live?", "What do they eat?", "Are they friendly?"]
answer = "This is an answer with about twenty-five tokens in it. " * 2


def guess_tokens(text):
    return max(1, round(len(text) / 4))


history = 0
total_sent = 0
for number, question in enumerate(questions, start=1):
    history += guess_tokens(question)
    total_sent += history
    print(f"Call {number}: sends {history:>4} tokens   {'#' * (history // 5)}")
    history += guess_tokens(answer)

print("Tokens sent in all calls together:", total_sent)

# TRY IT: make the chat longer by adding more questions. How fast does it grow?
