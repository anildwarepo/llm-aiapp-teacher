# Our agent from Lesson 29 with tools from an MCP server. It doesn't notice the difference!
import urllib.error
import urllib.request

from aikit.agent import run_agent
from aikit.mcp_tools import SCHOOL_SERVER, mcp_tools

ADDRESS = "http://127.0.0.1:8000/mcp"


def is_running(address):
    try:
        urllib.request.urlopen(address, timeout=2)
    except urllib.error.HTTPError:
        return True  # it answered, even if it doesn't like browsers
    except OSError:
        return False
    return True


server = ADDRESS if is_running(ADDRESS) else SCHOOL_SERVER
print("Using", server)
tools = mcp_tools(server)
print("Tools:", [tool.name for tool in tools])

messages = [{"role": "user", "content": "When does the Garden Club meet? And how long is it until 2027-03-12?"}]
reply = run_agent(messages, tools, on_step=lambda call, result: print("  used", call.name, call.args))
print(reply.text)

# TRY IT: start the server with --http in a second terminal, then run this again.
