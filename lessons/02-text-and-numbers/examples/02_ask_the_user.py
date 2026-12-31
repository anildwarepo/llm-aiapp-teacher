name = input("What is your name? ")
minutes = int(input("How many minutes do you read each day? "))

hours_a_year = minutes * 365 / 60
print(f"{name}, you read about {round(hours_a_year)} hours a year!")

# TRY IT: type a word instead of a number. Read the last line of the error.
