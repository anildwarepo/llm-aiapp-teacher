import re

PATTERNS = {
    "[EMAIL]": r"[\w.+-]+@[\w-]+\.[\w.]+",
    "[PHONE]": r"\+?\d[\d\s().-]{7,}\d",
}


def hide_private_info(text):
    """Replace emails and phone numbers before the text leaves your computer."""
    for label, pattern in PATTERNS.items():
        text = re.sub(pattern, label, text)
    return text


message = "Hi, I'm Ana. Write to ana.p@example.com or call 555-010-7788 after 3:05."
print("Before:", message)
print("After: ", hide_private_info(message))

# The name is still there! Patterns can find a phone number, but not every name.
# TRY IT: find a way to write a phone number that this misses.
