"""Checks your .env settings with one tiny call.

    uv run python -m aikit.check
"""

import sys

from . import ask, embed, embed_model_name
from .config import SetupError, model, provider, setting


def main():
    try:
        sign_in = "Entra ID" if setting("AI_AUTH").lower() == "entra" else "API key"
        if provider() in ("practice", "ollama"):
            sign_in = "not needed"
        print(f"Provider: {provider()}\nModel:    {model()}\nSign-in:  {sign_in}")
        print("Answer:  ", ask("Why is the sky blue? One short sentence.", max_tokens=1000))
        size = len(embed(["hello"])[0])
        print(f"Embeddings: {embed_model_name()} ({size} numbers per text)")
    except SetupError as problem:
        sys.exit(f"Setup problem: {problem}")
    except Exception as error:  # anything the provider or the network can throw at us
        sys.exit(f"That didn't work: {type(error).__name__}: {str(error)[:400]}\nLook at the table in Lesson 11.")
    print("Everything works!")


if __name__ == "__main__":
    main()
