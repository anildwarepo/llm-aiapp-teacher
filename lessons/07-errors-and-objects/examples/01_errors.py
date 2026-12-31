def average(numbers):
    return sum(numbers) / len(numbers)


for test in ([4, 8], [], ["a"]):
    try:
        print(test, "->", average(test))
    except ZeroDivisionError:
        print(test, "-> the list is empty")
    except TypeError as error:
        print(test, "-> wrong kind of value:", error)

print("The program is still running!")

# TRY IT: delete the two lines with ZeroDivisionError and run it again.
