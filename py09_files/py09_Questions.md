# py09 Questions

Type your answer on the line under each question. Use your own words. One or two sentences is enough. For multiple choice, type the letter and one sentence saying why.

### 1. What is a CSV file? What is usually on the first line?

Answer:

### 2. Why is a relative path like scores.csv better than a full path that starts with C?

Answer:

### 3. After split(","), why do the numbers still need int()?

Answer:

### 4. What happens when you open a file that already has text in it with "w"?

A) The new text is added to the end
B) Everything in the file is erased first
C) Python gives an error

Answer:

### 5. In Step 5 you changed w to a and ran it twice. What did report.txt look like, and why?

Answer:

### 6. A file called pets.csv has these three lines. How many times does the print line run, and why is Name,Age not printed?

```text
Name,Age
Rex,4
Milo,2
```

```python
with open("pets.csv", "r") as file:
    file.readline()
    for line in file:
        parts = line.strip().split(",")
        print(parts[0], "is", parts[1])
```

Answer:
