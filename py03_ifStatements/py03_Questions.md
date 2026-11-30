# py03 Questions

Type your answer on the line under each question. Use your own words. One or two sentences is enough. For multiple choice, type the letter and one sentence saying why.

### 1. What does a comparison like `score >= 60` give back?

A) A number
B) True or False
C) The word score

Answer: B. True or false. This checks if the score is equal or greater than 60

### 2. What is the difference between one equal sign and two equal signs?

Answer: One equal sign assigns something while two equal signs check true or false.

### 3. How does Python know which lines are inside an if statement?

Answer: Indentation or blocks is the way python checks if lines are inside if statements.

### 4. In grades.py, why does the range check use or instead of and?

Answer: And would have python check to things at once. For the grades program, the eror would not run if the user enters an ammount over 100 because its checking for both 100 and 0 not either or.

### 5. In Step 5 the B check was changed from >= 80 to > 80. What letter did 80 get, and why?

Answer: 80 got the letter c. The greater than sign was set to 80 which if you wrote 80 it would go to the next letter because equal was not a condition.

### 6. Read this code. The score is 75. Which print line inside the chain runs, and does Done print? Explain in one sentence.

```python
score = 75
if score >= 90:
    print("A")
elif score >= 70:
    print("C or better")
elif score >= 60:
    print("D")
else:
    print("F")
print("Done")
```

Answer: The chain with greater than or equal to 70 would run. Done would print after everything because it is not indented.
