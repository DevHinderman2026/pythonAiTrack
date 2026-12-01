# py05 Questions

Type your answer on the line under each question. Use your own words. One or two sentences is enough. For multiple choice, type the letter and one sentence saying why.

### 1. What is the difference between defining a function and calling it?

Answer: Defining a function is telling python what it is and its conditions. Calling a function executes it in the program.

### 2. In calculate_tax(10.00), what is 10.00?

A) A parameter
B) An argument
C) A return value

Answer: B. An argument. This is because the 10.00 is inside the parens with the tax.

### 3. What is the difference between return and print?

Answer: Print prints something on screen while a return returns a function's values.

### 4. What is a local variable?

Answer: A local variable is something that only a function can see. It's different from global. Global means the whole program can see it.

### 5. In Step 5 main sent price into calculate_tax instead of subtotal. What went wrong, and why did the tax come out as $0.18?

Answer: One of the variables in the program was set to price instead of a subtotal. The 18 cents came from 7% of $2.50.

### 6. Read this code. What value does a hold, and what value does b hold?

```python
def double(number):
    return number * 2

def main():
    a = double(3)
    b = double(a)
    print(a, b)

if __name__ == "__main__":
    main()
```

Answer: A would hold 6 and b would hold 12.
