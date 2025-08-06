# Console-Based Calculator in Python

This is a simple, interactive calculator application written in Python. It allows users to perform **basic arithmetic operations** — addition, subtraction, multiplication, and division — through the command-line interface. The calculator also handles invalid numeric inputs and protects against division by zero errors.

---

## Table of Contents

- [Features](#features)
- [How It Works](#how-it-works)
  - [Functions](#functions)
  - [Input Handling](#input-handling)
  - [Control Flow](#control-flow)
- [How to Run](#how-to-run)
- [Sample Run](#sample-run)
- [Future Enhancements](#future-enhancements)
- [Author](#author)
- [License](#license)

---

## Features

- Supports four operations: addition (`+`), subtraction (`-`), multiplication (`*`), and division (`/`)
- Handles invalid number input using a `try-except` block
- Detects and handles division by zero
- Runs continuously in a loop until the user chooses to exit
- Case-insensitive and user-friendly input prompts

---

## How It Works

### Functions

The calculator defines four functions to perform each arithmetic operation:

```python
def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error: Division by zero"
    return x / y
