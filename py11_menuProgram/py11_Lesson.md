# py11 Lesson: Menu Programs and Classes

You make a menu program that keeps running until the user picks Quit. You also learn what a class is and how to keep a list of objects.

## What to know

1. A menu loop shows the choices, does the one the user picks, and shows the menu again. while True: with break on Quit ends it. Each choice gets its own function.
2. A class is a plan for a kind of object. class Member: starts a class. An object is one thing made from that plan. Avery and Blake can be two Member objects with their own data.
3. Attributes are the data an object holds, like member.name and member.points.
4. The constructor, __init__, runs every time a new object is made. Member("Avery", 120) stores the values with self.name = name and self.points = points.
5. self means this object. A method is a function inside a class, like def add_points(self, amount):. member.add_points(50) changes only that member.
6. __str__ returns the text for an object, so print(member) prints something like Casey - 140 points.
7. sorted(members, key=lambda member: member.points, reverse=True) sorts members by points, highest first.

## Step 1. Set up

1. Tell Claude: "Make a folder called py11_menuProgram in my repository folder."
2. On GitHub, open py11_Questions.md in this lesson folder. Activate Download raw file. Do the same for members.csv.
3. Tell Claude: "Move py11_Questions.md and members.csv from my Downloads folder into my py11_menuProgram folder."

## Step 2. Main program: Club Manager

Tell Claude:

"Write a Python program called club.py and save it in my py11_menuProgram folder. Put a header comment at the top.

Make a Member class with a name and points, a constructor, an add_points method, and a str method that returns text like Casey - 140 points.

When the program starts, it loads members.csv into a list of Member objects and prints Loaded, the number, and members. If the file is missing, it starts with an empty list.

Then it shows this menu until Quit. The title is CLUB MANAGER. The choices are 1 Add member, 2 Record points, 3 Show leaderboard, 4 Quit. Use get_int and get_text from my py10_errorHandling tickets.py.

Add member asks for a name and adds the member with 0 points.
Record points lists the members with numbers, asks which member, asks points to add from 1 to 50, and prints the new total.
Show leaderboard prints the members sorted by points, highest first.
Quit prints Goodbye.

Each menu choice is its own function. Use a main function. Give every function and the class a comment."

## Step 3. Run it

In the terminal, type: python club.py

You should hear Loaded 3 members, then the menu.

1. Choose 1 and add Jordan.
2. Choose 2. Pick Blake and add 50. You should hear Blake now has 145 points.
3. Choose 3. You should hear Blake 145, Casey 140, Avery 120, Jordan 0.
4. Choose 4. You should hear Goodbye.

## Step 4. Explain

Tell Claude:

"Read me the Member class one line at a time. Tell me what self means each time it shows up."

Then ask Claude: "When I add 50 points to Blake, how does the program change only Blake's points?"

## Step 5. Break it on purpose

Tell Claude:

"In club.py, change the add_points method so it says points = self.points + amount, without self in front of the first points. Do not run it yet."

Before you run it, say what you think Blake's points will be after you add 50. Then run it, choose 2, add 50 to Blake, and choose 3. Ask Claude: "Why did Blake's points not change?"

Tell Claude to put self back.

## Step 6. Make it yours

Have Claude write a program with a Track class. Each track has a title and a number of plays, and an add_play method that adds 1 to the plays. Make a list of 3 of your tracks. Call add_play on one track three times, then print every track. Before you run it, say what that track's plays will be. Then run it and check.

## Step 7. Answer the questions

Open py11_Questions.md. Type your answer under each question in your own words. Do not have Claude write the answers. Save the file.

## Step 8. Push

Commit with the summary py11 menu program and classes. Push.

## Turn in

All of these, pushed to your py11_menuProgram folder:

1. club.py and your own program
2. py11_Questions.md with your answers
