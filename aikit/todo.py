"""The marker for code that you still have to write."""


class YourTurn(Exception):
    """Shown when an exercise isn't finished yet."""


def todo():
    raise YourTurn("Replace todo() with your own code")
