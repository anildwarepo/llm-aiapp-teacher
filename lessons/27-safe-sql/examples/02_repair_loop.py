from aikit.database import run_sql

# A pretend model that makes two mistakes before it gets it right.
# This way you can watch the loop, even in practice mode.
tries = iter([
    "SELECT nme FROM students LIMIT 1",
    "SELECT name FROM student LIMIT 1",
    "SELECT name FROM students LIMIT 1",
])


def pretend_ask(messages):
    return next(tries)


messages = [{"role": "user", "content": "Give me the name of one student."}]
for attempt in range(3):
    sql = pretend_ask(messages)
    print(f"Try {attempt + 1}: {sql}")
    try:
        print("   It works:", run_sql(sql)[1])
        break
    except Exception as error:
        print("   Error:", error)
        messages.append({"role": "assistant", "content": sql})
        messages.append({"role": "user", "content": f"That failed: {error}. Fix the query."})

print(f"\nThe model saw {len(messages)} messages in the end.")

# TRY IT: change range(3) to range(2). What should an app say to the user then?
