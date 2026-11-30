# py05 Lesson: Functions

You make two programs that are split into functions. A function is a small named piece of a program that does one job.

## What to know

1. def starts a function. def calculate_tax(subtotal): makes a function called calculate_tax. The lines inside are indented.
2. Defining a function does not run it. Calling it runs it, like calculate_tax(8.25).
3. A parameter is the name in the parentheses of the def line. An argument is the value you send in when you call the function.
4. return sends a value back to the line that called the function. print only shows a value on the screen. A function with no return gives back None, and you cannot do math with None.
5. A variable made inside a function only exists inside that function. This is a local variable. Values go in through parameters and come out through return.
6. Most programs have a main function that holds the main steps in order. The last two lines start it: if __name__ == "__main__": and then main().

## Step 1. Set up

1. Tell Claude: "Make a folder called py05_functions in my repository folder."
2. On GitHub, open py05_Questions.md in this lesson folder. Activate Download raw file.
3. Tell Claude: "Move py05_Questions.md from my Downloads folder into my py05_functions folder."

## Step 2. Main program: Snack Bar with Functions

Tell Claude:

"Write a Python program called snack2.py and save it in my py05_functions folder. Put a header comment at the top and TAX_RATE = 0.07 as a constant.

It asks for the customer name, one item, the price, and the quantity.

Write these functions:
calculate_subtotal takes price and quantity and returns price times quantity.
calculate_tax takes a subtotal and returns subtotal times TAX_RATE.
format_money takes an amount and returns it as text with a dollar sign and 2 decimal places.
main asks the questions, calls the other functions, and prints the subtotal, tax, and total.

Give every function a comment with its purpose, parameters, and return value. End the file with the main guard."

## Step 3. Run it

In the terminal, type: python snack2.py

Type Jordan, Pretzel, 2.50, 4. You should hear subtotal $10.00, tax $0.70, total $10.70.

## Step 4. Explain

Tell Claude:

"Read me main in snack2.py one line at a time. Each time it calls a function, tell me what value goes in and what comes back."

Then ask Claude: "Which functions return a value? Why don't they just print?"

## Step 5. Break it on purpose

Tell Claude:

"In snack2.py, change calculate_tax so it prints the tax instead of returning it. Do not run it yet."

Before you run it, say what you think will happen. Then run it with the same answers. Ask Claude: "What does this error mean? Why did changing return to print cause it?"

Tell Claude to put return back.

## Step 6. Make it yours

Have Claude write a program with a function called seconds_to_time. It takes a track length in seconds and returns text like 3:25. main asks for one track length and prints it using the function. Before you run it, pick a length and figure out what it should print. Then run it and check.

## Step 7. Answer the questions

Open py05_Questions.md. Type your answer under each question in your own words. Do not have Claude write the answers. Save the file.

## Step 8. Push

Commit with the summary py05 functions. Push.

## Turn in

All of these, pushed to your py05_functions folder:

1. snack2.py and your own program
2. py05_Questions.md with your answers
