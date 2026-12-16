import os

LINE = "I meant to delete the retry shim Friday, but billing, auth, and two undocumented cron jobs now route through it — removing it isn't cleanup anymore, it's a controlled demolition."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
