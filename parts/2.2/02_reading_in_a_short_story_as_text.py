# Listing 2.1 Reading in a short story as text sample in Python
from pathlib import Path

Path(__file__).parent
file_path = Path(__file__).parent / "the-verdict.txt"

raw_text = ""
with open(file_path, "r") as f:
    raw_text = f.read()

print(f"Read file: [{file_path}]")
print("-- Metadata --")
print("Character number:", len(raw_text))
print()

first_x_characters = 200
print(f"-- Content (first {first_x_characters} characters) --")
print(raw_text[:first_x_characters])
