import json

def inspect_structure(data, depth=0):
  indent = "  " * depth
  if isinstance(data, dict):
    print(f"{indent}object ({len(data)} keys):")
    for key, value in data.items():
      print(f"{indent}  - {key}: {type(value).__name__}")
      if isinstance(value, (dict, list)):
        inspect_structure(value, depth + 2)
  elif isinstance(data, list):
    print(f"{indent}array ({len(data)} items)")
    if data:
      inspect_structure(data[0], depth + 1)
  else:
    print(f"{indent}{type(data).__name__}: {data}")


def main():
  print("paste a single line JSON string (or 'q' to quit):")
  while True:
    raw = input("\nJSON.> ").strip()
    if raw.lower() == "q":
      break
    try:
      parsed = json.loads(raw)
      inspect_structure(parsed)
    except json.JSONDecodeError as e:
      print(f"invalid JSON.: {e}")

if __name__ == "__main__":
  main()
