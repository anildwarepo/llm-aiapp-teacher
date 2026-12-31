from aikit import embed, embed_model_name


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def similarity(a, b):
    return dot(a, b) / (dot(a, a) ** 0.5 * dot(b, b) ** 0.5)


sentence = "I lost my dog"
others = ["My puppy ran away", "Where is my dog?", "The cat is sleeping", "Two plus two is four"]

vectors = embed([sentence] + others)
print("Model:", embed_model_name())
print("The first 5 numbers:", [round(n, 3) for n in vectors[0][:5]], "...")
print(f"\nHow close to '{sentence}'?")
for text, vector in zip(others, vectors[1:]):
    score = similarity(vectors[0], vector)
    print(f"  {score:5.2f}  {'#' * round(max(score, 0) * 30):<30} {text}")

# TRY IT: write your own sentences. Can you find two that surprise you?
