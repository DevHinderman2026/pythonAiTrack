# py06 Questions

Type your answer on the line under each question. Use your own words. One or two sentences is enough. For multiple choice, type the letter and one sentence saying why.

### 1. What is a list? Why is it better than making a separate variable for every score?

Answer: A list is where you can store different values. A list is better so that each variable is stored and you wouldn't have to keep referencing it all the time. You can use a for loop for that.

### 2. In a list of 10 items, what is the index of the last item?

A) 10
B) 9
C) 11

Answer: B) The last item in the index would be nine. Python always starts the index at zero.

### 3. What does append do?

Answer: Append would add an item to a list. However, it always adds after the last item.

### 4. In your own words, how does find_highest find the highest score?

Answer: The highest score only gets replaced if there's a bigger one, and then it is returned when the loop is done.

### 5. In Step 5 the lowest started at 0. What did the program print, and why?

Note: In my Step 5, the break was different. The append line in main was moved out of the for loop, instead of starting the lowest at 0.

Answer: Since the append was not indented correctly, every score when it printed the results was 60 because only 60 was added.

### 6. Read this code. It causes an error. What goes wrong, and why?

```python
scores = [70, 80, 90]
print(scores[3])
```

Answer: The index is out of range, producing an out of range error, so have it print at index 2.
