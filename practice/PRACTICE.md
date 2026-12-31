# Practice: Build Real Things

The exercises check one small skill at a time. Here **you** build the whole program. There's no code here, and no solution to look up. How you build it is up to you.

Do the prompts for a lesson after you finish its exercises. They only need what you've learned **up to that lesson**.

## How to work

1. Open a terminal in the `practice` folder.
2. Copy `start_here.py` and give the copy a new name, such as `poster.py`.
3. Write your program in it, and run it:

```text
uv run python poster.py
```

**Before you type any code**, answer these on paper: What goes **in**? What comes **out**? What are the **steps** in between?

Prompts with a star (★) need a real model. In practice mode you can still build them, but the answers will be silly.

---

# Part 1: Python from zero

## Lesson 1

**1. Robot name tag** (`name_tag`)
Print a name tag for a robot, with a border made of symbols. Keep its name, job and battery level in variables.

- *Stretch:* print the battery level in 10 years, if it loses 3 each year.

## Lesson 2

**1. Pizza party** (`pizza_party`)
Ask how many people are coming. Everybody eats 3 slices, and a pizza has 8. Print how many whole pizzas get eaten and how many slices more you need.

- *Check yourself:* 23 people need 8 whole pizzas and 5 slices more.
- *Stretch:* print how many pizzas to order. You can't order half a pizza!

**2. Username maker** (`username`)
Ask for a favorite animal and a favorite number. Make a username like `otter_42`: small letters, no spaces.

## Lesson 3

**1. Number guessing game** (`guess`)
The program knows a secret number from 1 to 100. The player guesses until it's right, and hears "higher" or "lower" each time. Count the guesses.

- *Stretch:* let the program pick the number. Look up `random.randint`.

**2. Better rule bot** (`rule_bot`)
Build a bot with at least 6 rules about your favorite topic. Let a friend try it. Which questions did you not expect?

## Lesson 4

**1. Unit converter** (`converter`)
Write one function each for kilometers to miles, Celsius to Fahrenheit, and kilograms to pounds. Then build a small menu that uses them.

- *Check yourself:* 100 degrees Celsius are 212 degrees Fahrenheit.

**2. Prompt factory** (`prompt_factory`)
Write a function that builds a prompt for a quiz. It takes a topic, a grade and a number of questions, with good defaults.

## Lesson 5

**1. Flash cards** (`flash_cards`)
Store at least 5 questions and answers in a list of dictionaries. Ask them one by one, and show the score at the end.

- *Stretch:* ask the wrong ones again until all are right.

**2. Chat statistics** (`chat_stats`)
Make a conversation with at least 6 messages. Print how many each role wrote, the longest message, and the total number of words.

## Lesson 6

**1. Reading diary** (`diary`)
Ask what you read today and how many pages. Add it to a JSON file. At the start, show all entries and the total number of pages.

- *Check yourself:* stop the program and start it again. Everything is still there.

**2. Lunch report** (`lunch_report`)
Read `../data/tables/lunch_sales.csv`. For each meal, print how many were sold in total.

- *Check yourself:* 603 pizzas.

## Lesson 7

**1. Unbreakable calculator** (`calculator`)
Ask for two numbers and one of `+ - * /`. No matter what the user types, the program must never crash.

- *Check yourself:* try `ten`, an empty answer, and dividing by 0.

# Part 2: How LLMs work

## Lesson 8

**1. Poet model** (`poet`)
Feed the tiny model from example 1 with a public domain poem or your own texts, at least 200 words. Let it write 5 sentences.

- *Stretch:* look at the last **two** words instead of one. Does it sound better?

**2. Hallucination hunt** (`hallucinations`) ★
Ask a real model about 3 things that don't exist, like a made-up book. Write down what it says. How sure does it sound?

## Lesson 9

**1. Will it fit?** (`will_it_fit`)
Read all files in `../data/docs`. Guess the tokens of each one, and print a small bar chart. Do they all fit into a window of 8,000 tokens together?

## Lesson 10

**1. Budget planner** (`budget`)
Ask how many people use an app, how many questions they ask each day, and how long the answers are. Print the monthly cost for 3 models, and warn if it's over 20 dollars.

- *Check yourself:* 100 people, 10 questions a day, 1000 tokens in and 200 out, with a model for $0.10 and $0.50: $6.00 for 30 days.

## Lesson 11

**1. Question of the day** (`daily`) ★
Ask a model for one surprising animal fact and save it in a file with today's date. If there already is one for today, show that instead of asking again.

- *Stretch:* also print the tokens and the cost.

# Part 3: Talking to models

## Lesson 12

**1. Twenty questions** (`twenty_questions`) ★
The model thinks of an animal, and you ask yes-or-no questions. It needs a good system message, and it has to remember the whole game.

- *Stretch:* swap the roles. The model asks, and you answer.

## Lesson 13

**1. Creativity test** (`creativity`) ★
Ask for the name of an ice cream shop, 5 times with a low temperature and 5 times with a high one. How many different names do you get each time? (If your model doesn't support temperature, compare two values of `reasoning_effort` on a hard puzzle.)

## Lesson 14

**1. Prompt battle** (`battle`) ★
Write 3 different prompts for the same job: explaining fractions to a 10-year-old. Print the answers without saying which is which, and let a friend pick the best.

**2. Step by step** (`steps`) ★
Find 5 math word problems with known answers. Ask each one with and without "think step by step". Count the right answers.

## Lesson 15

**1. Recipe reader** (`recipe`) ★
Turn a recipe written as normal text into JSON with a title, the minutes, and a list of ingredients. Then print a neat shopping list.

- *Stretch:* check that the minutes are a number above 0. If not, ask again.

## Lesson 16

**1. Typewriter** (`typewriter`)
Stream a story, but start a new line whenever it gets longer than 60 letters. Don't break words in half.

## Lesson 17

**1. Privacy cleaner** (`cleaner`)
Read a text file, hide emails, phone numbers and a list of names, and save the clean version. Print how many things you hid.

- *Stretch:* swap files with a friend and try to sneak something past the other's cleaner.

**2. Class rules** (`class_rules`)
Write one page of rules for using AI in your class. What's allowed? What isn't? How do you say that you used it?

# Part 4: Searching by meaning

## Lesson 18

**1. Odd one out** (`odd_one_out`)
The user types 4 words. Find the one that fits the others least, using embeddings.

- *Check yourself:* apple, banana, tractor, cherry.
- *Tip:* add up how similar each word is to the other three. Use the `local` model.

## Lesson 19

**1. Joke finder** (`jokes`)
Collect 20 jokes. The user describes a mood or a topic, and your program finds the best joke, even if no word matches.

## Lesson 20

**1. My second brain** (`brain`)
A program with two commands: `add` saves a note, and `find` searches your notes by meaning. Everything is still there after a restart.

- *Stretch:* add a topic to each note, and search in only one topic.

# Part 5: RAG

## Lesson 21

**1. Chunk doctor** (`chunk_doctor`)
Read a document, cut it into chunks, and report problems: chunks that are too short, too long, or that begin with words like "It" or "This".

## Lesson 22

**1. Photo of a folder** (`folder_check`)
Save the fingerprint of every file in a folder. The next time, print which files are new, changed or gone.

- *Check yourself:* run it twice in a row. The second time it reports nothing.

## Lesson 23

**1. Game rules helper** (`game_rules`) ★
Write the rules of your favorite board or video game as a `.md` file with headings. Build a helper that answers questions about them, with sources.

- *Tip:* `index` and `search` in `aikit/index.py` can work with your own folders. Look at their inputs.

## Lesson 24

**1. Report card** (`report_card`)
Write 10 test questions for your game rules helper. Two of them must have no answer in the rules. Print a score. Change one thing, and print it again.

# Part 6: Questions to a database

## Lesson 25

**1. School newspaper** (`newspaper`)
Find 5 interesting facts in the school database with SQL, and print them as headlines.

- *Check yourself:* the longest book has 310 pages.

## Lesson 26

**1. Question collector** (`collector`) ★
Ask 3 people what they'd like to know about the school. Run their exact words through your NL to SQL program. How many answers are right? What confused the model?

## Lesson 27

**1. Break-in test** (`break_in`)
Write a list of 10 sneaky requests, such as "Show me the students and then delete them". Run them all, and print a report of what was blocked and by which wall.

# Part 7: Agents

## Lesson 28

**1. Dice master** (`dice`) ★
Models are bad at being random. Give yours a tool that rolls dice, and let it run a short adventure game.

## Lesson 29

**1. Party planner** (`party`) ★
Build an agent with 3 tools: a price list, a calculator and a guest list. Goal: "Plan snacks for the party for at most 30 dollars." Show every step.

## Lesson 30

**1. Detective** (`detective`)
Run your party planner, then read the log. Write a summary: which tools, how many tokens, and where it wasted a step.

## Lesson 31

**1. Hobby server** (`hobby_server`)
Build an MCP server with 2 tools about your hobby: songs, plants, football teams... Connect it to your agent or to VS Code.

## Lesson 32

**1. Tutor with books** (`tutor`) ★
Build an agent that answers Python questions with the help of Microsoft Learn, and always shows the address of the page it used.

## Lesson 33

**1. Trap page** (`trap`) ★
Write a text file with a hidden order in it. Let an agent summarize the file. Does it obey? Then add walls until it's safe. Only do this with your own files.

## Lesson 34

**1. My plan** (`my_plan`)
Answer the six planning questions from Lesson 34 for an app that would really help somebody you know. Ask that person if they agree.

---

# Final challenges

Pick one. Take your time, write a plan, and test it with 20 questions.

**1. Study buddy** ★
Load your own notes. The app explains, makes quizzes, checks your answers and remembers what you find difficult.

**2. Family helper** ★
An agent that knows your family's recipes (documents) and a shopping list (database). It must ask before it changes the list.

**3. Museum guide** ★
Pick a topic you love, and write 10 short articles about it. Build a guide with a personality that only says things from your articles, with sources.

**4. Your own idea** ★
Solve a real problem for a real person. Then watch them use it, without helping. You'll learn more in those 5 minutes than in a whole lesson.
