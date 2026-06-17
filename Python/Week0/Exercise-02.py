"""Build 2 — Token counter
Write a function count_tokens(text) that returns the number of words in a string (split by spaces). Write main() that prompts for text and prints "Token count: [number]". This is how AI apps estimate API cost before calling the model."""

def main():
  text = input("Enter text: ")
  print(f"Token count: {count_tokens(text)}")

def count_tokens(text):
  return len(text.split())

main()

