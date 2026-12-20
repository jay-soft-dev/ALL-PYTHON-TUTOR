FILE_NAME = "expenses.txt"


def add_entry(item, amount):
    try:
        amount_num = float(amount)
    except ValueError:
        print("Error: Amount sankhya (number) madhe taka.")
        return

    with open(FILE_NAME, "a", encoding="utf-8") as f:
        f.write(f"{item} | {amount_num}\n")
    print(f"Saved: {item} -> {amount_num}")


def show_entries():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            lines = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print("Ajun file tayar jhalele nahi. Adhi entry add kara.")
        return

    if not lines:
        print("File rikami aahe.")
        return

    print("\n--- Saved Entries ---")
    total = 0.0
    for i, line in enumerate(lines, start=1):
        print(f"{i}. {line}")
        parts = line.split("|")
        if len(parts) == 2:
            try:
                total += float(parts[1].strip())
            except ValueError:
                pass
    print(f"Total Amount: {total}\n")


def clear_entries():
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        pass
    print("Saglya entries clear kelya (file reset).")


def main():
    while True:
        print("1. Add Entry")
        print("2. View All & Total")
        print("3. Reset File")
        print("4. Exit")
        choice = input("Choice (1-4): ").strip()

        if choice == "1":
            item = input("Item/Note: ").strip()
            amount = input("Amount: ").strip()
            add_entry(item, amount)
        elif choice == "2":
            show_entries()
        elif choice == "3":
            clear_entries()
        elif choice == "4":
            print("Bye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()