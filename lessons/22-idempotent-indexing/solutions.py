# LESSON 22 SOLUTIONS
#
# Try the exercises first! Your answer does not have to look like this one.
# If the tests pass, your answer is right.

import hashlib


def ex1_fingerprint(text):
    """Exercise 1: Give back the first 8 letters of the sha256 hexdigest of the text."""
    return hashlib.sha256(text.encode()).hexdigest()[:8]


def ex2_needs_work(name, text, stored):
    """Exercise 2: stored is a dictionary {file name: fingerprint}. True if the file
    is new, or if its fingerprint is different now."""
    return stored.get(name) != ex1_fingerprint(text)


def ex3_gone(files, stored):
    """Exercise 3: files is {name: text}, stored is {name: fingerprint}. Give back a
    sorted list of names that are stored but no longer in files."""
    return sorted(name for name in stored if name not in files)


def ex4_extra_ids(name, old_count, new_count):
    """Exercise 4: A file had old_count chunks and now has new_count. Which ids must be
    deleted? For ("a.md", 4, 2): ["a.md#2", "a.md#3"]. If it grew, give back []."""
    return [f"{name}#{number}" for number in range(new_count, old_count)]


def ex5_sync(files, stored, embed_file):
    """Exercise 5 (challenge): Make stored match files. Call embed_file(name) only for
    new or changed files, and store their new fingerprint. Remove files that are gone.
    Give back how many files you embedded."""
    count = 0
    for name, text in files.items():
        if ex2_needs_work(name, text, stored):
            embed_file(name)
            stored[name] = ex1_fingerprint(text)
            count += 1
    for name in ex3_gone(files, stored):
        del stored[name]
    return count
