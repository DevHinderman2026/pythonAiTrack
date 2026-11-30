# py09 Lesson: Reading and Writing Files

You make two programs that use files. You learn how to read data from a CSV file, how to write a report file, and what to do when a file is missing.

## What to know

1. A CSV file is a text file where each line is one row and commas separate the columns. The first line is usually a header with the column names.
2. A relative path is just the file name, like scores.csv. Python looks in the folder the program runs from. Always run a program from inside its lesson folder.
3. with open("scores.csv", "r") as file: opens a file for reading. Python closes it when the indented part ends. for line in file: reads one line at a time. file.readline() before the loop skips the header.
4. line.strip().split(",") turns "Avery,88,92,79" into ["Avery", "88", "92", "79"]. The numbers are still text, so they need int() before math.
5. os.path.exists("scores.csv") gives True if the file is there. Check first so the program does not crash. This needs import os.
6. open with "w" writes a new file and erases anything already in it. open with "a" adds to the end. file.write("text\n") writes one line. The backslash n starts a new line.
7. from datetime import datetime, then datetime.now().strftime("%Y-%m-%d %H:%M") gives the date and time as text.

## Step 1. Set up

1. Tell Claude: "Make a folder called py09_files in my repository folder."
2. On GitHub, open py09_Questions.md in this lesson folder. Activate Download raw file. Do the same for scores.csv.
3. Tell Claude: "Move py09_Questions.md and scores.csv from my Downloads folder into my py09_files folder."

## Step 2. Main program: Scoreboard From a File

Tell Claude:

"Write a Python program called filescores.py and save it in my py09_files folder. Put a header comment at the top. It is the scoreboard from py08, but it reads the scores from scores.csv. Copy in the total, sort, and table functions from my py08_nestedData scoreboard.py.

Write a function called read_scores that reads scores.csv with a relative path, skips the header line, and returns the list of names and the list of lists of scores.

If scores.csv is missing, print Error: could not find scores.csv and end without crashing.

Print the leaderboard table. Then write a file called report.txt with open and w. The first line is SCOREBOARD REPORT. The second line is the date and time. Then one line for each player with their name and total, highest first. Print Report saved to report.txt at the end.

Use a main function. Give every function a comment."

## Step 3. Run it

In the terminal, type: python filescores.py

1. You should hear the table with Devon first at 292, then Avery, Casey, Blake, and Emery. Then Report saved. Tell Claude: "Read me report.txt."
2. Tell Claude: "Rename scores.csv to scores_old.csv." Run the program. You should hear the error message, not a crash. Tell Claude to rename it back.

## Step 4. Explain

Tell Claude:

"Read me read_scores one line at a time. Then trace it with the line for Avery. Tell me what the line looks like after strip, after split, and after the numbers are turned into ints."

Then ask Claude: "How does the program skip the header line?"

## Step 5. Break it on purpose

Tell Claude:

"In filescores.py, change the open for report.txt from w to a. Do not run it yet."

Before you run it, say what you think report.txt will look like if you run the program two times. Then run it two times and have Claude read you report.txt. Ask Claude: "Why does report.txt look like that?"

Tell Claude to change it back to w.

## Step 6. Make it yours

Have Claude make a CSV file of your releases, with a header line and columns for the title, the year, and the number of tracks. Then have it write a program that reads the file and prints the total number of tracks. Before you run it, figure out the total yourself. Then run it and check.

## Step 7. Answer the questions

Open py09_Questions.md. Type your answer under each question in your own words. Do not have Claude write the answers. Save the file.

## Step 8. Push

Commit with the summary py09 files. Push.

## Turn in

All of these, pushed to your py09_files folder:

1. filescores.py, scores.csv, report.txt, and your own program and CSV file
2. py09_Questions.md with your answers
