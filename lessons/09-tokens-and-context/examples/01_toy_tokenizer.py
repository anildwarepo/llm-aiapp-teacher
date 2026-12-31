# A toy tokenizer. Real ones learn their pieces from lots of text.
PIECES = ["un", "believ", "able", "play", "ing", "ed", "re", "er", "the", "cat", "s"]


def tokenize(word):
    tokens = []
    while word:
        # the longest piece that fits at the start, or else one single letter
        fits = [p for p in PIECES if word.startswith(p)]
        piece = max(fits, key=len) if fits else word[0]
        tokens.append(piece)
        word = word[len(piece):]
    return tokens


for word in ["cats", "playing", "replayed", "unbelievable", "zebra"]:
    print(f"{word:<14}{tokenize(word)}")

# "zebra" falls apart because none of our pieces fit. Rare words cost more tokens!
# TRY IT: add pieces so that "zebra" needs only 2 tokens.
