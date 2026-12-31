"""aikit: the small toolbox this course uses to talk to AI models.

You can read every file in here. You'll build most of these ideas yourself
in the lessons, so by the end nothing in this folder will be a mystery.
"""

from .cost import cost_of
from .embeddings import embed, embed_model_name
from .llm import Reply, ToolCall, ask, chat, stream
from .todo import todo

__all__ = ["Reply", "ToolCall", "ask", "chat", "cost_of", "embed", "embed_model_name", "stream", "todo"]
