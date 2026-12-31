# No AI here. For clear rules, plain code is the best tool!
def choose(clear_rules=False, needs_documents=False, needs_counting=False, steps_unknown=False):
    if clear_rules:
        return "Plain code"
    if steps_unknown:
        return "An agent with tools"
    if needs_counting:
        return "NL to SQL"
    if needs_documents:
        return "RAG"
    return "One good prompt"


ideas = {
    "Convert miles to kilometers": {"clear_rules": True},
    "Turn my notes into a poem": {},
    "Answer questions about the handbook": {"needs_documents": True},
    "Which meal sold best in November?": {"needs_counting": True},
    "Plan my week from the club list, my notes and the weather": {"steps_unknown": True},
}
for idea, facts in ideas.items():
    print(f"{idea:<60}{choose(**facts)}")

# TRY IT: add three app ideas of your own.
