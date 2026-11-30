# py12 Lesson: Final Project

You plan and build one bigger program that uses what you learned in py01 through py11. You write the plan first, then have Claude build the program one function at a time. After each function, you run it and explain it before you go on.

This lesson takes more than one class. Push your work at the end of every class.

## What to know

1. A bigger program is easier to build one piece at a time. Build a piece, run it, make sure it works, then add the next. If something breaks, it was probably the last piece you added.
2. Start with a skeleton: main and the function names, where each function only prints its own name. It runs from the first day.
3. A plan says what the program does in order, what data it stores, and what functions it needs, with what goes in and what comes back for each one.
4. A test plan is a list of answers to try, written before you run the program, with what should happen for each one.

## Step 1. Set up

1. Tell Claude: "Make a folder called py12_finalProject in my repository folder."
2. On GitHub, open py12_Questions.md in this lesson folder. Activate Download raw file.
3. Tell Claude: "Move py12_Questions.md from my Downloads folder into my py12_finalProject folder."

## Step 2. Pick a project

Option A. Quiz Tracker. A club took 3 quizzes and needs a score report.

1. Ask how many members, 1 to 6, using get_int.
2. Ask each member's name using get_text.
3. Ask each member's score on each of the 3 quizzes, 0 to 100.
4. Print a leaderboard sorted by total, highest first, with each name, total, and average with 2 decimal places.
5. Print the top scorer, and the hardest quiz, which is the quiz with the lowest average.
6. Write the leaderboard to quiz_results.txt, with the date and time at the top.

Option B. Your own program. It can be about your music or anything else. It must have checked input, a list of lists or a list of objects, a total or average, a sorted report on the screen, a report file with the date and time, and a main function with at least 3 other functions. Tell Mr. McMaster your idea before you start the plan.

## Step 3. Write the plan

Open py12_Questions.md. Answer Part 1, the plan, yourself. Save it and push it before you build anything. You can ask Claude questions while you plan, but the plan is in your words.

## Step 4. Build the skeleton

Tell Claude:

"Read my plan in py12_Questions.md in my py12_finalProject folder. Make a program called project.py in the same folder with a header comment, a main function, and every function in my plan, with a comment for each one. Each function only prints its own name for now. main calls them in the order in my plan. End the file with the main guard."

Run it with python project.py. You should hear each function name, in order.

## Step 5. Build one function at a time

Tell Claude:

"In project.py, write the real code for [function name] only. It should [what your plan says it does]. Do not change any other function."

Before you go on to the next function:

1. Run it. If it asks for input, try a good answer and a wrong one.
2. Say back to Claude, in your own words, what the function does, what goes in, and what comes back. Ask Claude if you got it right.

## Step 6. Test

Run the program with every answer in your test plan. If something is wrong, tell Claude what you typed, what you expected, and what happened, and have it fix the code.

For Option A, one test: 2 members. Jordan with 90, 85, 90. Sam with 80, 70, 91. You should hear Jordan first with 265 and 88.33, Sam with 241 and 80.33, Jordan as top scorer, and quiz 2 as the hardest quiz.

When it works, tell Claude: "Read me the report file."

## Step 7. Explain the whole program

Tell Claude:

"Ask me three questions about how my program works, one at a time. Wait for my answer each time. Tell me if I got it right, and if not, explain it."

## Step 8. Answer the questions

Open py12_Questions.md. Answer Part 2. Use your own words. Do not have Claude write the answers. Save the file.

## Step 9. Push

Commit with the summary py12 final project. Push.

## Turn in

All of these, pushed to your py12_finalProject folder:

1. project.py and the report file it makes
2. py12_Questions.md with your plan and your answers
