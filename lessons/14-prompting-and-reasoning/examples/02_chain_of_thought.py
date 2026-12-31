from aikit import ask

problem = "A class has 3 packs of 4 pens. They lose 5 pens. How many pens are left?"

prompt = f"""{problem}
Think step by step. Then write the result on the last line as "Answer: ..."."""

text = ask(prompt)
print(text)

# Our program only needs the number, and it's always on the last line
last_line = text.strip().splitlines()[-1]
answer = last_line.replace("Answer:", "").strip()
print("The program found:", answer)
print("Correct!" if answer.startswith("7") else "Not correct. Check the steps!")

# TRY IT: with a real model, try a much harder problem. Check the steps yourself!
