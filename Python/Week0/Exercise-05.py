"""Build 5 — The boss challenge: no hints
Build a "model info printer": write a function describe_model(name, provider, cost_per_1k_tokens) that returns a formatted string: "Model: [name] | Provider: [provider] | Cost: $[cost] per 1k tokens". Write main() that calls describe_model with GPT-4o, Anthropic Claude Sonnet, and Gemini Flash — print all three. No hints. No reveal button. Just build."""

def main():
  print(describe_model("GPT-4o", "OpenAI", 0.005))
  print(describe_model("Claude Sonnet", "Anthropic", 0.003))
  print(describe_model("Gemini Flash", "Google", 0.00035))


def describe_model(name, provider, cost_per_1k_tokens):
  return f"Model: ${name} | Provider ${provider} | Cost ${cost_per_1k_tokens} per 1k tokens "

main()