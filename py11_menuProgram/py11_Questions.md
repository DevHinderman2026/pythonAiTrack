# py11 Questions

Type your answer on the line under each question. Use your own words. One or two sentences is enough. For multiple choice, type the letter and one sentence saying why.

### 1. What is the difference between a class and an object?

Answer:

### 2. In club.py, which of these is a method?

A) name
B) points
C) add_points

Answer:

### 3. What does the constructor do, and when does it run?

Answer:

### 4. What does self mean inside a class?

Answer:

### 5. In Step 5 you took self out of add_points. What happened to Blake's points, and why?

Answer:

### 6. Read this code. At the end, what is a.value and what is b.value?

```python
class Counter:
    def __init__(self, start):
        self.value = start

    def add_one(self):
        self.value = self.value + 1

a = Counter(5)
b = Counter(10)
a.add_one()
a.add_one()
b.add_one()
print(a.value, b.value)
```

Answer:
