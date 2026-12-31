import time

from aikit import stream

question = [{"role": "user", "content": "Tell me a story about an otter."}]

start = time.perf_counter()
first = None
answer = ""
for piece in stream(question):
    if first is None:
        first = time.perf_counter() - start
    answer += piece  # collect the pieces, so we can save the whole answer
    print(piece, end="", flush=True)

total = time.perf_counter() - start
print(f"\n\nFirst word after {first or 0:.2f} s, all {len(answer)} letters after {total:.2f} s")

# TRY IT: print each piece with end="|" to see where the pieces begin and end.
