from aikit import chat


def get_weather(city):
    """A pretend weather service, so this works offline."""
    weather = {"Oslo": "3 degrees, snow", "Cairo": "31 degrees, sunny"}
    return weather.get(city, "unknown city")


tools = [{
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "The weather right now in a city.",
        "parameters": {
            "type": "object",
            "properties": {"city": {"type": "string", "description": "For example: Oslo"}},
            "required": ["city"],
        },
    },
}]

messages = [{"role": "user", "content": "What is the weather in Oslo? Do I need boots?"}]

reply = chat(messages, tools=tools)
messages.append(reply.message)
print("The model wrote text:", repr(reply.text))

for call in reply.tool_calls:
    print("The model wants:", call.name, call.args)
    result = get_weather(**call.args)  # ** turns {"city": "Oslo"} into city="Oslo"
    print("We ran it and got:", result)
    messages.append({"role": "tool", "tool_call_id": call.id, "content": result})

print("Final answer:", chat(messages, tools=tools).text)

# TRY IT: ask "Tell me a joke." instead. Does the model use the tool?
