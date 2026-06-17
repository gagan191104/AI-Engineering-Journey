"""Build 1 — Greeting bot
Write a function greet(name) that returns "Hello, [name]! Welcome to AI engineering." Write main() that asks the user for their name and calls greet(). Call main() at the bottom. Test with your own name.
"""


def greet():
  name = input("What is your name? ")
  print(f"Hello,{name}! Welcome to AI engineering")
  return name

greet()