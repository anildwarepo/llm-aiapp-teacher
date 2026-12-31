"""Reads your .env file and connects to the AI provider you picked (Lesson 11)."""

import os
from functools import lru_cache
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")  # never replaces settings that are already there

ADDRESSES = {
    "openai": "https://api.openai.com/v1",
    "claude": "https://api.anthropic.com/v1/",
    "ollama": "http://localhost:11434/v1",
}
MODELS = {"openai": "gpt-6-luna", "claude": "claude-haiku-5-5", "ollama": "llama3.2"}
ENTRA_SCOPE = "https://ai.azure.com/.default"


class SetupError(Exception):
    """Something in the .env file is missing or wrong."""


def setting(name, default=""):
    return os.environ.get(name, default).strip()


def provider():
    name = setting("AI_PROVIDER", "practice").lower() or "practice"
    if name not in ("practice", "openai", "foundry", "claude", "ollama", "custom"):
        raise SetupError(f"AI_PROVIDER={name} is not a choice. Look at .env.example.")
    return name


def model():
    name = setting("AI_MODEL") or MODELS.get(provider(), "")
    if provider() == "practice":
        return "practice-model"
    if not name:
        raise SetupError("Add AI_MODEL to your .env file.")
    return name


def credentials():
    """An API key, or a function that fetches a fresh Entra ID token."""
    if setting("AI_AUTH", "key").lower() == "entra":
        if provider() != "foundry":
            # An Entra token must only ever be sent to Microsoft.
            raise SetupError("AI_AUTH=entra only works with AI_PROVIDER=foundry.")
        from azure.identity import DefaultAzureCredential, get_bearer_token_provider

        return get_bearer_token_provider(DefaultAzureCredential(), ENTRA_SCOPE)
    key = setting("AI_API_KEY")
    if provider() == "ollama":
        return key or "ollama"  # it's your own computer, so any text will do
    if not key or key.startswith("paste-"):
        raise SetupError("Add your AI_API_KEY to the .env file, or set AI_PROVIDER=practice.")
    return key


@lru_cache
def client():
    """The connection to your provider. It is made once and then reused."""
    from openai import OpenAI

    address = setting("AI_BASE_URL") or ADDRESSES.get(provider(), "")
    if not address or "YOUR-RESOURCE" in address:
        raise SetupError("Add your AI_BASE_URL to the .env file.")
    # The library waits and tries again by itself when the server is busy.
    return OpenAI(base_url=address, api_key=credentials(), max_retries=3, timeout=60)
