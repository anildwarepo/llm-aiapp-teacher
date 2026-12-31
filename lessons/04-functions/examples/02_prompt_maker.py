def make_prompt(question, reader="a beginner", sentences=3):
    """Build a clear message for an AI."""
    return (
        f"Answer the question for {reader}.\n"
        f"Use at most {sentences} sentences.\n"
        f"Question: {question}"
    )


print(make_prompt("How do magnets work?"))
print("---")
print(make_prompt("How do magnets work?", reader="a pirate", sentences=1))

# TRY IT: add an input called language, with "English" as the default.
