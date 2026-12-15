import os

TEXT = "You said 'no rush' on Tuesday, so I took you at your word; Friday still managed to ambush me."

def main():
    path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "."), "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

if __name__ == "__main__":
    main()
