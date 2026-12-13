import os

ENTRY = "★★☆☆☆ Level 87 paladin here: my sacred oath was to save the realm; his was to save all 63 elixirs for a harder boss than the final boss. I died rich. Would not quest again."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
