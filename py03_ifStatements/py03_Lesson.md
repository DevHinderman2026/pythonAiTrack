# py03 Lesson: Making Decisions with If

You make two programs that make decisions. Each one checks what the user typed and does different things depending on the answer.

## What to know

1. A comparison asks a yes or no question and gives back True or False. The comparisons are: == equal, != not equal, < less than, > greater than, <= less than or equal, >= greater than or equal.
2. One equal sign stores a value. Two equal signs compare two values.
3. An if statement runs some lines only when its comparison is True. The if line ends with a colon, and the lines inside it are indented 4 spaces. else runs when the comparison is False.
4. elif means else if. Python checks each choice from the top down, runs the first one that is True, and skips the rest. That is why order matters.
5. and is True only when both sides are True. or is True when at least one side is True.

## Step 1. Set up

1. Tell Claude: "Make a folder called py03_ifStatements in my repository folder."
2. On GitHub, open py03_Questions.md in this lesson folder. Activate Download raw file.
3. Tell Claude: "Move py03_Questions.md from my Downloads folder into my py03_ifStatements folder."

## Step 2. Main program: Grade Checker

Tell Claude:

"Write a Python program called grades.py and save it in my py03_ifStatements folder. Put a header comment at the top.

It asks for a student name and a score from 0 to 100, a whole number.

If the score is below 0 or above 100, it prints Error: score must be 0 to 100, and nothing else. Use or for this check.

Otherwise it prints the name, then grade, then the letter. 90 to 100 is A, 80 to 89 is B, 70 to 79 is C, 60 to 69 is D, below 60 is F. Then it prints passed for 60 or higher, or did not pass.

Use an if, elif, else chain for the letter. Put Input, Processing, and Output comments above each part."

## Step 3. Run it

In the terminal, type: python grades.py

1. Taylor, 87. You should hear Taylor grade B, and passed.
2. Sam, 105. You should hear the error message only.
3. Test the edge: run it with 59, then 60. 59 should not pass. 60 should pass.

## Step 4. Explain

Tell Claude:

"Read me grades.py one part at a time. For each if, elif, and else, tell me the question it asks and what happens when the answer is yes."

Then ask Claude: "Why does the range check use or instead of and?"

## Step 5. Break it on purpose

Tell Claude:

"In grades.py, move the check for D to the top of the letter grade chain, so it checks for 60 or higher first. Do not run it yet."

Before you run it, say what letter you think 87 will get. Then run it with 87. Ask Claude: "Why did 87 get that letter?"

Tell Claude to put the order back.

## Step 6. Make it yours

Have Claude write a program that asks how many plays a track has, and prints a label: under 100 is New, 100 to 999 is Growing, 1000 or more is Popular. Before you run it, say what label 99, 100, and 1000 should get. Then run it and check.

## Step 7. Answer the questions

Open py03_Questions.md. Type your answer under each question in your own words. Do not have Claude write the answers. Save the file.

## Step 8. Push

Commit with the summary py03 if statements. Push.

## Turn in

All of these, pushed to your py03_ifStatements folder:

1. grades.py and your own program
2. py03_Questions.md with your answers
