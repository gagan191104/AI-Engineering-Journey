"""Build 3 — Clean AI output
Write a function clean(text) that: (1) strips leading/trailing whitespace, (2) replaces "**" with "" (removes markdown bold), (3) converts to title case. Write main() that prompts for raw AI output and prints the cleaned version. Hint: chain .strip(), .replace(), .title()."""

def main():
  raw = input("Enter raw AI output: ")
  print(clean(raw))

def clean(text):
  return text.strip().replace("**", "").title()

main()