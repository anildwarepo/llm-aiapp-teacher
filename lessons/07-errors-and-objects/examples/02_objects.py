from dataclasses import dataclass, field


@dataclass
class Chat:
    """A conversation that remembers its messages."""

    name: str
    messages: list = field(default_factory=list)  # a new, empty list for each chat

    def add(self, role, content):
        self.messages.append({"role": role, "content": content})

    def show(self):
        print(f"--- {self.name} ---")
        for message in self.messages:
            print(f"{message['role']}: {message['content']}")


homework = Chat("Homework help")
homework.add("user", "What is a prime number?")
homework.add("assistant", "A number that only 1 and itself divide evenly.")
homework.show()

# TRY IT: make a second chat. Do the two mix up their messages?
