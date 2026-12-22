# Calculator

A command line calculator in Python. You type a math expression, and it checks that the expression is valid and prints the result. If something is wrong, it prints an error and lets you try again.

It supports parentheses, decimal numbers, negative numbers and these operators: `+ - * / ^ % $ & @ ~ ! #`

## Run

```
python main.py
```

```
Enter expression: 2 + 3 * 4
2+3*4 = 14
```

Press `Ctrl+C` to exit.

## How it works

`main.py` starts the calculator, and `calculator.py` reads the input, runs all the steps and prints the result.

First, `parser.py` turns the text into a list of numbers and operators. Then `minus_classifier.py` decides which type each minus is, and `validator.py` checks that the expression is legal. Finally, `evaluator.py` calculates the result using two stacks.

The operators are in the `operators` folder: `binary.py` has the ones that take two numbers, like `+` and `*`, and `unary.py` has the ones that take one number, like `!` and `~`. The errors are in `exceptions.py`.

The tests are in the `tests` folder, split into simple, complex, invalid and edge cases.

## Tests

```
pip install -r requirements.txt
python -m pytest
```
