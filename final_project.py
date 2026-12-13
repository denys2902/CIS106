"""Car Inventory Manager: add, view, find, delete, and save car records."""

import csv
import math
from datetime import date
from pathlib import Path

# Store the data and report next to the Python program.
DATA_FILE = Path(__file__).with_name("inventory.csv")
REPORT_FILE = Path(__file__).with_name("inventory_report.txt")
FIELD_NAMES = ["stock_id", "make", "model", "year", "price"]


def load_inventory():
    """Load saved cars into a list; start with an empty list if no file exists."""
    cars = []
    if DATA_FILE.exists():
        with DATA_FILE.open("r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            if reader.fieldnames != FIELD_NAMES:
                raise ValueError("The inventory file has an incorrect header.")
            for row in reader:
                row["year"] = int(row["year"])
                row["price"] = float(row["price"])
                cars.append(row)
    return cars


def save_inventory(cars):
    """Save the current list of cars, replacing old records with current data."""
    with DATA_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELD_NAMES)
        writer.writeheader()
        writer.writerows(cars)


def menu():
    """Display menu choices and return the user's selection."""
    print("\nCAR INVENTORY MANAGER")
    print("1. Add a car")
    print("2. View all cars")
    print("3. Find a car")
    print("4. Delete a car")
    print("5. Save inventory report")
    print("6. Quit")
    return input("Select a choice: ").strip()


def get_text(prompt, max_length):
    """Read a required text field and check that it fits the display table."""
    while True:
        value = input(prompt).strip()
        if value and len(value) <= max_length:
            return value
        print(f"Enter 1 to {max_length} characters.")


def get_year():
    """Keep asking until the user enters a valid whole-number model year."""
    while True:
        try:
            year = int(input("Year: "))
            if 1886 <= year <= date.today().year + 1:
                return year
        except ValueError:
            pass
        print("Enter a valid model year.")


def get_price():
    """Keep asking until the user enters a finite, nonnegative dollar price."""
    while True:
        try:
            price = float(input("Price ($): "))
            if math.isfinite(price) and 0 <= price <= 999999999:
                return round(price, 2)
        except ValueError:
            pass
        print("Enter a valid nonnegative price.")


def add_car(cars):
    """Collect car details, reject duplicate IDs, and save a new record."""
    print("\nADD A CAR")
    stock_id = get_text("Stock ID: ", 10).upper()
    for car in cars:
        if car["stock_id"] == stock_id:
            print("That stock ID already exists.")
            return

    make = get_text("Make: ", 15)
    model = get_text("Model: ", 20)
    year = get_year()
    price = get_price()

    new_car = {
        "stock_id": stock_id,
        "make": make,
        "model": model,
        "year": year,
        "price": price
    }
    # Save the updated list to the CSV file.
    cars.append(new_car)
    try:
        save_inventory(cars)
    except OSError:
        cars.pop()
        raise
    print("Car added successfully.")


def inventory_table(cars):
    """Build a readable text table with aligned columns and a total value."""
    if not cars:
        return "No cars in inventory."

    table = f"{'Stock ID':<12}{'Make':<16}{'Model':<22}{'Year':>6}{'Price':>16}\n"
    table += "-" * 72 + "\n"
    total = 0.0
    for car in cars:
        price = f"${car['price']:,.2f}"
        table += (f"{car['stock_id']:<12}{car['make']:<16}{car['model']:<22}"
                  f"{car['year']:>6}{price:>16}\n")
        total += car["price"]
    table += "-" * 72 + "\n"
    table += f"Total cars: {len(cars)}\n"
    table += f"Total inventory value: ${total:,.2f}"
    return table


def view_cars(cars):
    """Display every car currently stored in the inventory."""
    print("\nALL CARS")
    print(inventory_table(cars))


def find_car(cars):
    """Find cars by stock ID, make, or model, ignoring capitalization."""
    print("\nFIND A CAR")
    query = input("Enter stock ID, make, or model: ").strip().lower()
    if not query:
        print("Enter a search term.")
        return
    matches = []
    for car in cars:
        if (query in car["stock_id"].lower() or
                query in car["make"].lower() or
                query in car["model"].lower()):
            matches.append(car)
    if matches:
        print(inventory_table(matches))
    else:
        print("No matching cars found.")


def delete_car(cars):
    """Remove a car by stock ID after confirmation, then update the data file."""
    print("\nDELETE A CAR")
    stock_id = input("Enter stock ID to delete: ").strip().upper()
    for index, car in enumerate(cars):
        if car["stock_id"] == stock_id:
            print(f"Selected: {car['year']} {car['make']} {car['model']}")
            confirm = input("Delete this car (Y/N)? ").strip().upper()
            if confirm == "Y":
                removed = cars.pop(index)
                try:
                    save_inventory(cars)
                except OSError:
                    cars.insert(index, removed)
                    raise
                print("Car deleted successfully.")
            else:
                print("Delete canceled.")
            return
    print("Stock ID not found.")


def save_report(cars):
    """Export the current inventory table and total value to a text file."""
    with REPORT_FILE.open("w", encoding="utf-8") as file:
        file.write("CAR INVENTORY REPORT\n\n")
        file.write(inventory_table(cars) + "\n")
    print(f"Report saved to {REPORT_FILE.name}.")


def main():
    """Load stored cars, run the menu loop, and call the selected function."""
    print("Car Inventory Manager")
    print("Keep track of vehicles, search records, and save inventory reports.")
    try:
        cars = load_inventory()
        if not DATA_FILE.exists():
            save_inventory(cars)
    except (OSError, ValueError, KeyError) as error:
        print(f"Unable to load the data file: {error}")
        return

    while True:
        choice = menu()
        try:
            if choice == "1":
                add_car(cars)
            elif choice == "2":
                view_cars(cars)
            elif choice == "3":
                find_car(cars)
            elif choice == "4":
                delete_car(cars)
            elif choice == "5":
                save_report(cars)
            elif choice == "6":
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Enter a number from 1 to 6.")
        except OSError as error:
            print(f"Unable to save the file: {error}")


if __name__ == "__main__":
    main()
