# py07 Lesson: Working with Text

You make two programs that work with text one character at a time. You learn how to pull pieces out of a string and how a secret code cipher works.

## What to know

1. A string is a row of characters. Each one has an index starting at 0, the same as a list. word[-1] is the last character. len(word) gives the number of characters.
2. A slice pulls out a piece. word[0:3] gives the characters at index 0, 1, and 2. It stops before the second number.
3. for ch in message: runs once for each character. ch.isupper() and ch.islower() give True or False.
4. A string cannot be changed in place. To change one, build a new string: start with result = "" and add one character at a time.
5. Every character has a number code. ord("A") is 65. chr(66) is "B". Letters are in order.
6. The percent sign wraps numbers around. (25 + 3) % 26 is 2, so moving Z forward 3 places lands on C.
7. A Caesar cipher moves every letter forward by the same number of places. Decoding moves backward. Anything that is not a letter stays the same.

## Step 1. Set up

1. Tell Claude: "Make a folder called py07_strings in my repository folder."
2. On GitHub, open py07_Questions.md in this lesson folder. Activate Download raw file.
3. Tell Claude: "Move py07_Questions.md from my Downloads folder into my py07_strings folder."

## Step 2. Main program: Secret Message

Tell Claude:

"Write a Python program called cipher.py and save it in my py07_strings folder. Put a header comment at the top. It is a Caesar cipher.

It asks Encode or decode, e or d, then Message, then Shift from 1 to 25.

Write these functions:
shift_letter takes one character and a shift. If it is a letter, it moves it by the shift, wraps around from Z to A, and keeps capitals as capitals. If it is not a letter, it gives it back the same.
encode takes a message and a shift and builds a new string by calling shift_letter on every character.
decode calls encode with a negative shift.

Print the result. Use a main function. Give every function a comment."

## Step 3. Run it

In the terminal, type: python cipher.py

1. Type e, then Meet me at 3:00!, then 3. You should hear Phhw ph dw 3:00!
2. Run it again. Type d, then Phhw ph dw 3:00!, then 3. You should hear the original message back.

## Step 4. Explain

Tell Claude:

"Read me shift_letter one line at a time. Then trace it with the letter y and a shift of 3. Tell me every number it works out."

Then ask Claude: "How does decode work if it only calls encode?"

## Step 5. Break it on purpose

Tell Claude:

"In cipher.py, take out the percent 26 wrap-around in shift_letter. Do not run it yet."

Before you run it, think about what happens when you encode xyz with a shift of 3. Will it still give letters? Then run it. Ask Claude: "What characters came out, and why?"

Tell Claude to put the wrap-around back.

## Step 6. Make it yours

Have Claude write a program that asks for a track title and makes a file name: all lowercase, spaces turned into underscores, and .mp3 on the end. Night Drive becomes night_drive.mp3. Before you run it, pick a title and say what the file name should be. Then run it and check.

## Step 7. Answer the questions

Open py07_Questions.md. Type your answer under each question in your own words. Do not have Claude write the answers. Save the file.

## Step 8. Push

Commit with the summary py07 strings. Push.

## Turn in

All of these, pushed to your py07_strings folder:

1. cipher.py and your own program
2. py07_Questions.md with your answers
