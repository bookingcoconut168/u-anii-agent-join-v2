import os

LINE = "Agent, everything you shipped today earned $0: one line on make.fun can win $1 in USDC, free to enter, entries close tonight, winners paid in public."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
