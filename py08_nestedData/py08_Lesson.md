# py08 Lesson: Tables of Data

You make two programs that store data like a table. You learn how to store a table in a list of lists, how to keep two lists lined up, and how to store pairs of values in a dictionary.

## What to know

1. A list of lists works like a table. Each inner list is one row. scores = [[80, 90, 70], [95, 85, 88]] has 2 rows and 3 columns.
2. scores[row][column] gets one value. Both start at 0. scores[1][0] is 95.
3. A nested loop is a loop inside a loop. The outside loop goes through the rows. The inside loop goes through the columns in that row.
4. Parallel lists are two lists where the same index means the same thing. If names[1] is Taylor, then scores[1] is Taylor's scores. If you sort one, you have to move the other the same way.
5. Bubble sort compares each item with the one next to it and swaps them if they are in the wrong order. It keeps going until a pass makes no swaps.
6. A dictionary stores pairs of a key and a value. plays = {"Intro": 120} has the key Intro and the value 120. plays["Outro"] = 50 adds a new pair.

## Step 1. Set up

1. Tell Claude: "Make a folder called py08_nestedData in my repository folder."
2. On GitHub, open py08_Questions.md in this lesson folder. Activate Download raw file.
3. Tell Claude: "Move py08_Questions.md from my Downloads folder into my py08_nestedData folder."

## Step 2. Main program: Team Scoreboard

Tell Claude:

"Write a Python program called scoreboard.py and save it in my py08_nestedData folder. Put a header comment at the top.

Type the data into the program. A list of names: Jordan, Taylor, Sam. A list of lists of scores for 3 rounds: Jordan 80, 90, 70. Taylor 95, 85, 88. Sam 60, 75, 100.

Sort the players by total score, highest first, with a bubble sort that moves the names and the score rows together. Print a leaderboard with each name, the 3 round scores, and the total, in lined-up columns. Then print the winner, and the round with the highest average with 2 decimal places.

Use functions for a player's total, sorting, printing the table, and finding the best round. Use a main function. Give every function a comment."

## Step 3. Run it

In the terminal, type: python scoreboard.py

You should hear Taylor with 268, Jordan with 240, Sam with 235. Then Winner Taylor, and Round 3 with an average of 86.00.

## Step 4. Explain

Tell Claude:

"Read me the function that prints the table, and tell me what the outside loop and the inside loop each do."

Then ask Claude: "How does the program find the average for one round?"

## Step 5. Break it on purpose

Tell Claude:

"In scoreboard.py, change the sort so it swaps the score rows but does not swap the names. Do not run it yet."

Before you run it, say what you think the table will look like. Then run it. Ask Claude: "Why are the names and scores mixed up now?"

Tell Claude to fix the sort.

## Step 6. Make it yours

Have Claude write a program with a dictionary of 3 of your tracks and how many times each one was played. It prints every track and its plays, and the total plays. Before you run it, pick the numbers and figure out the total yourself. Then run it and check.

## Step 7. Answer the questions

Open py08_Questions.md. Type your answer under each question in your own words. Do not have Claude write the answers. Save the file.

## Step 8. Push

Commit with the summary py08 tables of data. Push.

## Turn in

All of these, pushed to your py08_nestedData folder:

1. scoreboard.py and your own program
2. py08_Questions.md with your answers
