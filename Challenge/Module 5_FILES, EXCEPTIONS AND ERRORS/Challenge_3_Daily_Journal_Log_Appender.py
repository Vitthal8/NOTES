import datetime

JOURNAL_FILE = "daily_journal.txt"
print("--- Daily Journal ---")

while True:
    entry = input("Enter your journal entry (or 'quit' to exit): ").strip()
    if entry == "quit":
        break
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    formatted_entry = f"{timestamp}: {entry}\n"

    with open(JOURNAL_FILE, "a") as file:
        file.write(formatted_entry)

    print("Entry added.")

print("Goodbye! Journal entries saved.")