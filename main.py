import os

# Revised excuse: wet polish explains the silence, the manicure outlasts it.
SENTENCE = (
    "I read it at 11:40 with wet cherry-red nail polish, held both hands "
    "up like a surgeon for ten minutes, then surfaced three days later "
    "still protecting the manicure."
)


def main():
    """Write the one-sentence excuse where the grader reads it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
