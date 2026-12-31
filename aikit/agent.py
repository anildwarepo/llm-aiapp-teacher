"""A small agent: a model that uses tools in a loop until the job is done (Lesson 29)."""

import json
from dataclasses import dataclass
from typing import Callable

from .llm import chat


@dataclass
class Tool:
    """A function that the model may ask for."""

    name: str
    description: str
    parameters: dict  # the JSON schema of the inputs
    run: Callable
    needs_ok: bool = False  # True: a person has to say yes first

    @property
    def spec(self):
        """The way providers want to hear about a tool."""
        about = {"name": self.name, "description": self.description, "parameters": self.parameters}
        return {"type": "function", "function": about}


def use_tool(call, tools, approve=None):
    """Run the tool the model asked for. Problems become text, so the model can react."""
    tool = next((tool for tool in tools if tool.name == call.name), None)
    if tool is None:
        return f"Error: there is no tool called {call.name}."
    if tool.needs_ok and not (approve and approve(call)):
        return "The user said no. Don't try this again."
    try:
        result = tool.run(**call.args)
    except Exception as error:  # a broken tool must not break the agent
        return f"Error: {type(error).__name__}: {error}"
    text = result if isinstance(result, str) else json.dumps(result, ensure_ascii=False, default=str)
    return text[:6000]  # a giant result would fill up the context window


def run_agent(messages, tools, max_steps=8, on_step=None, approve=None):
    """Think, act, look, repeat. Adds everything to messages, and gives back the last Reply.

    on_step(call, result)   is called after each tool, so you can show what happens
    approve(call)           is asked before tools with needs_ok=True
    """
    for _ in range(max_steps):
        reply = chat(messages, tools=[tool.spec for tool in tools])
        messages.append(reply.message)
        if not reply.tool_calls:
            return reply
        for call in reply.tool_calls:
            result = use_tool(call, tools, approve)
            messages.append({"role": "tool", "tool_call_id": call.id, "content": result})
            if on_step:
                on_step(call, result)
    # Out of steps: one last call without tools, so the user still gets an answer
    note = {"role": "user", "content": "You are out of steps. Answer now with what you have."}
    reply = chat(messages + [note])
    messages.append(reply.message)
    return reply
