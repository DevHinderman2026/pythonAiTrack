# py04 Lesson: Loops

You make two programs that repeat things. You learn the two kinds of loops in Python and how to count inside a loop.

## What to know

1. A loop runs the same lines more than once. The lines inside it are indented, the same as an if.
2. A while loop repeats as long as its comparison is True. When it becomes False, the loop ends. If it never becomes False, the loop never ends. This is an infinite loop. Press Control plus C to stop it.
3. A counter starts at 0 and goes up by 1, like count = count + 1. A running total starts at 0 and adds a value, like total = total + amount. Set both to 0 before the loop.
4. A for loop runs once for each value. range(1, 6) gives 1, 2, 3, 4, 5. It stops before the second number.
5. import random lets you use random numbers. random.randint(1, 100) picks a whole number from 1 to 100.

## Step 1. Set up

1. Tell Claude: "Make a folder called py04_loops in my repository folder."
2. On GitHub, open py04_Questions.md in this lesson folder. Activate Download raw file.
3. Tell Claude: "Move py04_Questions.md from my Downloads folder into my py04_loops folder."

## Step 2. Main program: Number Guessing Game

Tell Claude:

"Write a Python program called guess.py and save it in my py04_loops folder. Put a header comment at the top.

The computer picks a secret whole number from 1 to 100. It keeps asking Your guess until the player gets it, using a while loop. After each wrong guess it prints Too low or Too high. It counts the guesses.

When the player gets it, print You got it in, the number, and guesses. Then use a for loop to print Guess chart, followed by one star for each guess.

Put Input, Processing, and Output comments above each part."

## Step 3. Run it

Tell Claude: "In guess.py, make the secret number always 42 for now, and put a comment saying to change it back."

In the terminal, type: python guess.py

Guess 50, then 25, then 42. You should hear Too high, Too low, You got it in 3 guesses, and 3 stars.

Tell Claude to put the random number back. Play one real game.

## Step 4. Explain

Tell Claude:

"Read me guess.py one part at a time. For each loop, tell me what it repeats and what makes it stop."

Then ask Claude: "Which variable is the counter, and where does it start at 0?"

## Step 5. Break it on purpose

Tell Claude:

"In guess.py, change the guess chart loop so the range stops at the number of guesses, with no plus 1. Make the secret number 42 again. Do not run it yet."

Before you run it, say how many stars you think 3 guesses will print. Then run it and guess 50, 25, 42. Ask Claude: "Why did the chart print that many stars?"

Tell Claude to fix the chart loop and put the random number back.

## Step 6. Make it yours

Have Claude write a program that asks how many tracks are on a release, then asks for the length of each track in minutes using a for loop. It prints the total length. Before you run it, pick your answers and figure out the total yourself. Then run it and check.

## Step 7. Answer the questions

Open py04_Questions.md. Type your answer under each question in your own words. Do not have Claude write the answers. Save the file.

## Step 8. Push

Commit with the summary py04 loops. Push.

## Turn in

All of these, pushed to your py04_loops folder:

1. guess.py and your own program
2. py04_Questions.md with your answers
