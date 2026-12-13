import tkinter as tk
from tkinter import ttk, messagebox
import math
from pathlib import Path


class Employee:
    """Store employee information and calculate a bonus."""

    def __init__(self, first_name, last_name, salary):
        # Set the employee's name and annual salary.
        self.first_name = first_name
        self.last_name = last_name
        self.salary = salary

    def compute_bonus(self, rate):
        # Multiply the salary by the decimal bonus rate.
        return self.salary * rate


class BonusWindow:
    """Display the bonus and save each result to a text file."""

    def __init__(self, root):
        # Build the input and output widgets for the bonus calculator.
        self.root = root
        self.employee = Employee("John", "Smith", 50000)
        root.title("Employee Bonus Calculator - Problem 2")
        root.geometry("480x350")
        root.resizable(False, False)

        frame = ttk.Frame(root, padding=24)
        frame.pack(fill="both", expand=True)
        ttk.Label(frame, text="Employee Bonus Calculator",
                  font=("Arial", 18, "bold")).grid(row=0, column=0,
                                                  columnspan=2, pady=(0, 22))
        ttk.Label(frame, text="Employee:").grid(row=1, column=0, sticky="w")
        ttk.Label(frame, text=f"{self.employee.first_name} {self.employee.last_name}").grid(
            row=1, column=1, sticky="w")
        ttk.Label(frame, text="Salary:").grid(row=2, column=0, sticky="w", pady=5)
        ttk.Label(frame, text=f"${self.employee.salary:,.2f}").grid(
            row=2, column=1, sticky="w")
        ttk.Label(frame, text="Bonus rate (example 0.10):").grid(
            row=3, column=0, sticky="w", pady=10)
        self.rate_entry = ttk.Entry(frame, width=16)
        self.rate_entry.grid(row=3, column=1, sticky="w", padx=(8, 0))
        self.rate_entry.focus_set()

        self.calculate_button = ttk.Button(frame, text="Calculate and Save",
                                           command=self.calculate_bonus)
        self.calculate_button.grid(row=4, column=0, columnspan=2, pady=12)

        self.result = tk.StringVar(value="Bonus: —")
        ttk.Label(frame, textvariable=self.result, font=("Arial", 15, "bold")).grid(
            row=5, column=0, columnspan=2, pady=(10, 0))

        self.results_path = Path(__file__).with_name("bonus_results.txt")
        self.status = tk.StringVar(value="Results will be saved to bonus_results.txt.")
        ttk.Label(frame, textvariable=self.status).grid(
            row=6, column=0, columnspan=2, pady=(14, 0))

    def save_result(self, rate, bonus):
        # Append mode creates the file when it is missing and keeps old results.
        with self.results_path.open("a", encoding="utf-8") as file:
            file.write(f"Employee: {self.employee.first_name} {self.employee.last_name}\n")
            file.write(f"Salary: ${self.employee.salary:,.2f}\n")
            file.write(f"Bonus rate: {rate:.2%}\n")
            file.write(f"Bonus: ${bonus:,.2f}\n\n")

    def calculate_bonus(self):
        # Read the rate, validate it, then display the computed bonus.
        try:
            rate = float(self.rate_entry.get())
            if not math.isfinite(rate) or rate < 0:
                raise ValueError
            bonus = self.employee.compute_bonus(rate)
        except ValueError:
            messagebox.showerror("Invalid input", "Enter a nonnegative number, such as 0.10.")
            return

        self.result.set(f"Bonus: ${bonus:,.2f}")
        try:
            self.save_result(rate, bonus)
            self.status.set("Result saved to bonus_results.txt.")
        except OSError:
            self.status.set("Unable to save the result.")
            messagebox.showerror("File error", "The result could not be saved.")


def main():
    # Start the graphical program and wait for user input.
    root = tk.Tk()
    BonusWindow(root)
    root.mainloop()


if __name__ == "__main__":
    main()
