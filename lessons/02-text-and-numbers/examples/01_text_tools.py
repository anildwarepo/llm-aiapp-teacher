messy = "   Can I bring my PHONE to school??   "

clean = messy.strip().lower()
print("Before:", messy)
print("After: ", clean)
print("Letters:", len(clean))
print("Words:  ", clean.split())
print("Is it about phones?", "phone" in clean)

# AI models work with tokens, which are pieces of words (Lesson 9).
# A rough rule for English: one token is about 4 letters.
print("About this many tokens:", len(clean) // 4)

# TRY IT: change the message. Which tool removes the question marks?
