# The plain way, with the openai library. Needs a real provider in your .env file.
from openai import OpenAI

from aikit.config import client, model, provider

if provider() == "practice":
    print("You're in practice mode, so there is nothing to connect to.")
    print("Example 2 works in every mode. To run this one, set up a provider.")
else:
    connection: OpenAI = client()  # made from the settings in your .env file

    response = connection.chat.completions.create(
        model=model(),
        messages=[{"role": "user", "content": "Say hello to a new coder in one sentence."}],
    )

    print(response.choices[0].message.content)
    print("Input tokens: ", response.usage.prompt_tokens)
    print("Output tokens:", response.usage.completion_tokens)

    # TRY IT: print(response.model_dump_json(indent=2)) shows everything that came back.
