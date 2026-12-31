from aikit import ask

vague = "Tell me about photosynthesis."
clear = """Explain photosynthesis to a grade 8 student.
Use exactly 3 short bullet points and one everyday comparison.
If you use a science word, explain it in brackets."""

for name, prompt in (("Vague", vague), ("Clear", clear)):
    print(f"--- {name} ---")
    print(ask(prompt))
    print()

# In practice mode both answers are the same. With a real model you'll see a difference.
# TRY IT: add a limit, like "Don't use the word energy".
