# LESSON 21 SOLUTIONS
#
# Try the exercises first! Your answer does not have to look like this one.
# If the tests pass, your answer is right.

def ex1_by_length(text, size):
    """Exercise 1: Cut the text into pieces of size letters. The last one can be shorter."""
    return [text[i : i + size] for i in range(0, len(text), size)]


def ex2_paragraphs(text):
    """Exercise 2: Cut the text at empty lines ("\\n\\n"). Remove spaces around each
    piece, and leave out the empty ones."""
    return [part.strip() for part in text.split("\n\n") if part.strip()]


def ex3_overlap(words, size, overlap):
    """Exercise 3: words is a list. Make chunks of size words, where each chunk begins
    with the last overlap words of the one before. Stop when a chunk reaches the end.
    For 5 words, size 3 and overlap 1: [a b c], [c d e]"""
    chunks = []
    start = 0
    while True:
        chunks.append(words[start : start + size])
        if start + size >= len(words):
            return chunks
        start += size - overlap


def ex4_label(title, heading, text):
    """Exercise 4: Give back "title: heading", a new line, and the text."""
    return f"{title}: {heading}\n{text}"


def ex5_sections(text):
    """Exercise 5 (challenge): Give back a dictionary {heading: text}. A heading is a
    line that starts with "## ". Skip everything before the first heading. Join the lines
    of a section with spaces, and leave out empty lines."""
    sections = {}
    heading = None
    for line in text.splitlines():
        if line.startswith("## "):
            heading = line[3:].strip()
            sections[heading] = []
        elif heading and line.strip():
            sections[heading].append(line.strip())
    return {name: " ".join(lines) for name, lines in sections.items()}
