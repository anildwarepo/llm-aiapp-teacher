# Needs the internet, but no account.
import json

from aikit.mcp_tools import MICROSOFT_LEARN, mcp_tools

try:
    tools = mcp_tools(MICROSOFT_LEARN)
except Exception as error:  # no internet, or the server is down
    raise SystemExit(f"Can't reach the server. Are you online? ({type(error).__name__})")

print("Tools on this server:")
for tool in tools:
    print(f"  {tool.name}: {' '.join(tool.description.split())[:80]}...")

search = next(tool for tool in tools if tool.name == "microsoft_docs_search")
text = search.run(query="What is Python?")
print(f"\nThe search gave back {len(text)} letters. The titles:")

data, _ = json.JSONDecoder().raw_decode(text)  # read the JSON, ignore what comes after it
for result in data["results"][:5]:
    print("  -", result["title"])

# TRY IT: search for something else, like "what is a vector database".
