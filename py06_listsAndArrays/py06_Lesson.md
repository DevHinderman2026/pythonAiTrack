# py06 Lesson: Lists

You make two programs that store many values in a list. You learn how to get one item out of a list, how to loop through a list, and how to find the highest, lowest, and average yourself.

## What to know

1. A list holds many values in one variable, in order: scores = [88, 92, 75].
2. Each item has an index. Indexes start at 0. scores[0] is the first item. The last index is one less than the number of items. Asking for an index that does not exist causes an IndexError.
3. len(scores) gives the number of items. scores.append(60) adds 60 to the end.
4. for score in scores: runs once for each item, and score holds the next item each time.
5. To find the highest yourself: start with the first item as the highest so far. Loop through the list. Each time an item is bigger, it becomes the new highest so far. The lowest works the same way with smaller.
6. The average is the total divided by the number of items.

## Step 1. Set up

1. Tell Claude: "Make a folder called py06_listsAndArrays in my repository folder."
2. On GitHub, open py06_Questions.md in this lesson folder. Activate Download raw file.
3. Tell Claude: "Move py06_Questions.md from my Downloads folder into my py06_listsAndArrays folder."

## Step 2. Main program: Score Stats

Tell Claude:

"Write a Python program called scores.py and save it in my py06_listsAndArrays folder. Put a header comment at the top.

It asks How many scores, then asks Score 1, Score 2, and so on, and stores the scores in a list with append.

Write three functions that each take the list: find_highest, find_lowest, and calculate_average. Use your own loop in each one. Do not use the built-in max, min, or sum.

Print all the scores, the highest, the lowest, and the average with 2 decimal places. Use a main function. Give every function a comment."

## Step 3. Run it

In the terminal, type: python scores.py

Type 5, then 88, 92, 75, 92, 60. You should hear highest 92, lowest 60, average 81.40.

## Step 4. Explain

Tell Claude:

"Read me find_highest one line at a time. Then trace it with my 5 scores. Each time through the loop, tell me the score it looks at and the highest so far."

Then ask Claude: "How did the program fill the list from what I typed?"

## Step 5. Break it on purpose

Tell Claude:

"In scores.py, change find_lowest so the lowest so far starts at 0 instead of the first score. Do not run it yet."

Before you run it, say what you think the lowest will be. Then run it with the same scores. Ask Claude: "Why did the lowest come out that way?"

Tell Claude to fix it.

## Step 6. Make it yours

Have Claude write a program with a list of the names of your tracks. It prints them numbered starting at 1, then prints the last track using its index. Before you run it, say which index the last track is at. Then run it and check.

## Step 7. Answer the questions

Open py06_Questions.md. Type your answer under each question in your own words. Do not have Claude write the answers. Save the file.

## Step 8. Push

Commit with the summary py06 lists. Push.

## Turn in

All of these, pushed to your py06_listsAndArrays folder:

1. scores.py and your own program
2. py06_Questions.md with your answers
