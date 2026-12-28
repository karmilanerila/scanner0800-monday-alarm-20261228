"""Write the Monday one-line excuse entry to /output/entry.txt.

One line, 79 characters, punchline on the final word.
"""
import os

LINE = "My alarm rang, I got up, my blanket tackled me, and Monday is pressing charges."

def main():
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
