import os

ENTRY = "My Wi-Fi didn't drop — it went on strike after I asked it to load one more meeting."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
