# py04 Questions

Type your answer on the line under each question. Use your own words. One or two sentences is enough. For multiple choice, type the letter and one sentence saying why.

### 1. When does a while loop stop?

Answer: A while loop keeps running until a condition is false.

### 2. What is the difference between a counter and a running total?

Answer: A counter goes up by a set amount, while running totals have different lengths each time.

### 3. What numbers does range(1, 5) give?

A) 1, 2, 3, 4, 5
B) 1, 2, 3, 4
C) 0, 1, 2, 3, 4

Answer: B. Python always stops at the last number so it stops at 5 instead of counting it.

### 4. What is an infinite loop, and how do you stop one?

Answer: An infinite loop is a loop that keeps going forever and ever. To stop one while the program is running, use control c. If you want the program to not have an infinite loop itself, make sure that if the condition is true that there is a way for it to be false in the end.

### 5. In Step 5 the guess counter started at 1 instead of 0. What happened to the guess count and the star chart, and why?

Answer: The counter was set above 0. One guess was already counted. Therefore, when you played and guessed 4 times and got it right, it would be 5 guesses and 5 stars instead of 4 which we would actually want.

### 6. Read this code. How many times does the print line inside the loop run? What is the biggest number it prints?

```python
for i in range(1, 4):
    print(i * 2)
print("End")
```

Answer: The loop would run 3 times and then end. The biggest number it prints is 6.
