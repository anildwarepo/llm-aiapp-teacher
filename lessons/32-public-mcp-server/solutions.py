# LESSON 32 SOLUTIONS
#
# Try the exercises first! Your answer does not have to look like this one.
# If the tests pass, your answer is right.

def ex1_is_web(server):
    """Exercise 1: Is the server a web address? True if it starts with http:// or https://"""
    return server.startswith("http://") or server.startswith("https://")


def ex2_allowed(names, only):
    """Exercise 2: Give back the names that are in the list only. If only is None,
    give back all of them."""
    if only is None:
        return names
    return [name for name in names if name in only]


def ex3_shorten(text, limit):
    """Exercise 3: If the text is longer than limit, cut it there and add "... [cut]".
    Otherwise give it back as it is."""
    if len(text) > limit:
        return text[:limit] + "... [cut]"
    return text


def ex4_titles(results, count):
    """Exercise 4: results is a list of {"title": ..., "contentUrl": ...}. Give back the first
    count of them as text: "title (address)"."""
    return [f"{result['title']} ({result['contentUrl']})" for result in results[:count]]


def ex5_load_all(servers, load):
    """Exercise 5 (challenge): load(server) gives a list of tools, or raises an error if the
    server can't be reached. Give back two lists: all tools together, and the servers that failed."""
    tools = []
    failed = []
    for server in servers:
        try:
            tools += load(server)
        except Exception:
            failed.append(server)
    return tools, failed
