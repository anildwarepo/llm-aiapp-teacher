"""Send messages to a model and get a reply. Works with every provider.

    ask("Why is the sky blue?")                     one question, one answer (text)
    chat([{"role": "user", "content": "Hi"}])       a whole conversation (Reply)
    stream([{"role": "user", "content": "Hi"}])     the answer piece by piece
"""

import json
import time
from dataclasses import dataclass, field

from . import log, practice
from .config import client, model, provider
from .cost import cost_of


@dataclass
class ToolCall:
    """The model asking us to run one of our functions."""

    id: str
    name: str
    args: dict


@dataclass
class Reply:
    """What came back from the model."""

    text: str = ""
    tool_calls: list[ToolCall] = field(default_factory=list)
    input_tokens: int = 0
    output_tokens: int = 0
    finish_reason: str = "stop"
    model: str = ""

    @property
    def cost(self):
        """Dollars, or None if we don't know this model's price."""
        return cost_of(self.model, self.input_tokens, self.output_tokens)

    @property
    def message(self):
        """This reply as a message, ready to add to the history."""
        message = {"role": "assistant", "content": self.text}
        if self.tool_calls:
            message["tool_calls"] = [
                {"id": c.id, "type": "function", "function": {"name": c.name, "arguments": json.dumps(c.args)}}
                for c in self.tool_calls
            ]
        return message


def ask(question, system=None, **options):
    """Ask one question and get the answer as text."""
    messages = [{"role": "system", "content": system}] if system else []
    messages.append({"role": "user", "content": question})
    return chat(messages, **options).text


def chat(messages, tools=None, schema=None, **options):
    """Send a conversation and get a Reply.

    tools   = a list of functions the model may ask for (Lesson 28)
    schema  = the shape of the JSON you want back (Lesson 15)
    options = temperature, top_p, max_tokens, stop, reasoning_effort (Lesson 13)
    """
    start = time.perf_counter()
    if provider() == "practice":
        reply = practice.reply(messages, tools, schema, Reply, ToolCall, **options)
    else:
        reply = _to_reply(_send(messages, _build(tools, schema, options)))
    log.write(messages, reply, time.perf_counter() - start)
    return reply


def stream(messages, **options):
    """Like chat, but gives you the text in small pieces as it is written."""
    if provider() == "practice":
        reply = practice.reply(messages, None, None, Reply, ToolCall, **options)
        for word in reply.text.split(" "):
            time.sleep(0.03)
            yield word + " "
        return
    for chunk in _send(messages, _build(None, None, options), stream=True):
        if chunk.choices and chunk.choices[0].delta.content:
            yield chunk.choices[0].delta.content


# ---------- the part that hides the differences between providers ----------

_learned = {}  # what this model didn't like, so we only find out once


def _build(tools, schema, options):
    options = {name: value for name, value in options.items() if value is not None}
    if "max_tokens" in options and provider() in ("openai", "foundry"):
        options["max_completion_tokens"] = options.pop("max_tokens")  # the newer name
    if tools:
        options["tools"] = tools
    if schema:
        options["response_format"] = {
            "type": "json_schema",
            "json_schema": {"name": "answer", "strict": True, "schema": schema},
        }
    return options


def _send(messages, options, **extra):
    from openai import BadRequestError

    learned = _learned.setdefault((model(), "tools" in options), {})
    for _ in range(5):
        for name, value in learned.items():
            if value is None:
                options.pop(name, None)
            elif name == "swap":
                old, new = value
                if old in options:
                    options[new] = options.pop(old)
            else:
                options[name] = value
        try:
            return client().chat.completions.create(model=model(), messages=messages, **options, **extra)
        except BadRequestError as error:
            fix = _find_fix(str(error), options)
            if not fix or fix.items() <= learned.items():
                raise
            learned.update(fix)
    raise RuntimeError("This model rejected every version of the request.")


def _find_fix(problem, options):
    """Some models refuse some settings. Work out what to change."""
    if "reasoning_effort" in problem and "tools" in options and options.get("reasoning_effort") != "none":
        return {"reasoning_effort": "none"}  # GPT-6 only uses tools here with reasoning off
    for old, new in (("max_completion_tokens", "max_tokens"), ("max_tokens", "max_completion_tokens")):
        if old in options and old in problem:
            return {"swap": (old, new)}
    for name in ("temperature", "top_p", "reasoning_effort", "stop"):
        if name in options and name in problem:
            print(f"(note: {model()} doesn't support {name} here, so it was left out)")
            return {name: None}
    return None


def _to_reply(answer):
    choice = answer.choices[0]
    calls = []
    for call in choice.message.tool_calls or []:
        try:
            args = json.loads(call.function.arguments or "{}")
        except json.JSONDecodeError:
            args = {}  # models can write broken JSON; the tool will report what's missing
        calls.append(ToolCall(call.id, call.function.name, args if isinstance(args, dict) else {}))
    usage = answer.usage
    return Reply(
        text=choice.message.content or "",
        tool_calls=calls,
        input_tokens=usage.prompt_tokens if usage else 0,
        output_tokens=usage.completion_tokens if usage else 0,
        finish_reason=choice.finish_reason or "stop",
        model=model(),
    )
