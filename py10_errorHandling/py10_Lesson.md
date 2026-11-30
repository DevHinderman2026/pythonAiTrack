# py10 Lesson: Handling Errors

You make two programs that do not crash when the user types something wrong. You learn how to read an error message, how to catch an error with try and except, and how to write input functions you can use in any program.

## What to know

1. An exception is an error that happens while the program runs, like typing two when it wants a number. If it is not handled, the program stops and prints a traceback.
2. Read a traceback from the bottom up. The last line says the type of error. The lines above it say which line of code caused it.
3. Common errors: ValueError is a value that cannot be used, like int("two"). ZeroDivisionError is dividing by zero. FileNotFoundError is a missing file.
4. try and except catch errors. Python runs the lines under try. If one causes an error, it jumps to except instead of crashing. Name the error you expect, like except ValueError.
5. The line that might fail has to be inside the try. If it is above the try, the program still crashes.
6. A reusable input function is written once and used in any program. while True: keeps asking until the answer is good, and return ends the loop.

## Step 1. Set up

1. Tell Claude: "Make a folder called py10_errorHandling in my repository folder."
2. On GitHub, open py10_Questions.md in this lesson folder. Activate Download raw file.
3. Tell Claude: "Move py10_Questions.md from my Downloads folder into my py10_errorHandling folder."

## Step 2. Main program: Ticket Order

Tell Claude:

"Write a Python program called tickets.py and save it in my py10_errorHandling folder. Put a header comment at the top.

Write these reusable functions:
get_text keeps asking until the answer is not blank. On a blank it prints This cannot be blank. An answer of only spaces counts as blank.
get_int takes a prompt, a low number, and a high number. It keeps asking until the answer is a whole number in that range. Otherwise it prints Please enter a whole number from, the low number, to, the high number. Use try and except ValueError.

The program asks for the name with get_text. It shows the ticket types: 1 Student $5.00, 2 Adult $8.50, 3 Senior $6.25. It asks the ticket type 1 to 3 and the quantity 1 to 10 with get_int. Then it prints the name, ticket type, quantity, and total cost.

Use a main function. Give every function a comment. Put a comment on the try and except saying what error it catches."

## Step 3. Run it

In the terminal, type: python tickets.py

1. Press Enter with nothing typed. You should hear This cannot be blank. Then type Jordan.
2. Ticket type: two. You should hear the whole number message. Then type 2.
3. Quantity: 2.5. You should hear the message again. Then type 3.

You should hear Adult, 3 tickets, total $25.50.

## Step 4. Explain

Tell Claude:

"Read me get_int one line at a time. Then trace it when I type two, then 9, then 2, with a range of 1 to 3."

Then ask Claude: "How does while True ever stop in get_int?"

## Step 5. Break it on purpose

Tell Claude:

"In tickets.py, move the line in get_int that turns the answer into an int so it is above the try instead of inside it. Do not run it yet."

Before you run it, say what you think will happen when you type two for the ticket type. Then run it. Tell Claude: "Read me this traceback from the bottom up. What type of error is it, and why did it crash even though there is a try?"

Tell Claude to put the line back inside the try.

## Step 6. Make it yours

Have Claude add a get_yes_no function to tickets.py that returns True for y and False for n, and asks again for anything else. Then have Claude write a program that copies get_int and get_yes_no, asks for a track's tempo from 40 to 220, and asks whether the track is finished. Before you run it, pick three wrong answers to try. Then run it and try them.

## Step 7. Answer the questions

Open py10_Questions.md. Type your answer under each question in your own words. Do not have Claude write the answers. Save the file.

## Step 8. Push

Commit with the summary py10 error handling. Push.

## Turn in

All of these, pushed to your py10_errorHandling folder:

1. tickets.py and your own program
2. py10_Questions.md with your answers
