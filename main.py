import csv
import os

FILE = "bills.csv"

def load_bills():
    bills = []

    if os.path.exists(FILE):
        try:
            with open(FILE, "r", newline="") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    bills.append(row)
        except (OSError, csv.Error):
            print("Error reading file.")

    return bills


def add_bill():
    name = input("Enter bill name: ").strip()

    if not name:
        print("Bill name cannot be empty.")
        return

    try:
        amount = float(input("Enter bill amount in PKR: "))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

    except ValueError:
        print("Please enter a valid number.")
        return

    try:
        file_exists = os.path.exists(FILE)

        with open(FILE, "a", newline="") as f:
            writer = csv.writer(f)

            if not file_exists or os.path.getsize(FILE) == 0:
                writer.writerow(["Bill Name", "Amount"])

            writer.writerow([name, amount])

        print("Bill added successfully!")

    except OSError:
        print("File error. Bill could not be saved.")


def view_bills():
    bills = load_bills()

    if not bills:
        print("No bills found.")
        return

    print("\n----- All Bills -----")

    for bill in bills:
        print(bill["Bill Name"], "-", bill["Amount"], "PKR")


def show_total():
    bills = load_bills()

    total = 0

    for bill in bills:
        total += float(bill["Amount"])

    print("Total Bills Amount:", total, "PKR")


def main():
    while True:
        print("\n===== SAHULAT BILLS TRACKER =====")
        print("1. Add Bill")
        print("2. View Bills")
        print("3. Total Bills")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_bill()

        elif choice == "2":
            view_bills()

        elif choice == "3":
            show_total()

        elif choice == "4":
            print("Thank you for using Sahulat!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
