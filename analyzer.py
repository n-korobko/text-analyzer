from collections import Counter
from pathlib import Path
import string
import re

STOPWORDS = {
  "the", "a", "an", "and", "or", "to", "of", "in", "on", "at", "for", "is", "are",
  "was", "were", "be", "been", "with", "by", "that", "this", "it", "as", "from",
  "i", "you", "he", "she", "we", "they", "but", "not", "so"
}

def load_text(path: str) -> str:
    return Path(path).read_text(encoding="utf-8", errors="ignore")

def normalize(text: str) -> str:
    text = text.lower()
    text = re.sub(r"['`]", "'", text)
    return text.translate(str.maketrans("", "", string.punctuation))

def tokenize(text: str) -> list[str]:
    words = normalize(text).split()
    return [w for w in words if w and w not in STOPWORDS]

def word_freq(tokens: list[str]) -> Counter:
    return Counter(tokens)

def top_n(counter: Counter, n: int = 10) -> list[tuple[str, int]]:
    return counter.most_common(n)

def save_report(path: str, counter: Counter, total: int, unique: int) -> None:
    lines = [
        f"Total words (without stopwords): {total}",
        f"Unique words: {unique}",
        "Top 10 words:",
    ]
    for w, c in counter.most_common(10):
        lines.append(f"{w}: {c}")
    Path(path).write_text("\n".join(lines), encoding="utf-8")

def main():
    FILE = "samples/text.txt"
    text = load_text(FILE)
    tokens = tokenize(text)
    counter = word_freq(tokens)

    while True:
        print("\n--- TEXT ANALYZER ---")
        print("1. Show totals")
        print("2. Frequency of a word")
        print("3. Top N words")
        print("4. Save report to report.txt")
        print("5. Exit")
        choice = input("Choose (1-5: ").strip()

        if choice == "1":
            print(f"Total words: {len(tokens)} | Unique: {len(counter)}")
        elif choice == "2":
            w = input("Enter word: ").strip().lower()
            print(f"'{w}' -> {counter.get(w, 0)}")
        elif choice == "3":
            n = int(input("N = ") or "10")
            for w, c in top_n(counter, n):
                print(f"{w}: {c}")
        elif choice == "4":
            save_report("report.txt", counter, len(tokens), len(counter))
            print("Saved to report.txt")
        elif choice == "5":
            print("Bye!")
            break
        else:
            print("Invalid choice, try again.")
if __name__ == "__main__":
    main()