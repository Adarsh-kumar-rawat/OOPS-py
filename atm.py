import tkinter as tk
from tkinter import messagebox, simpledialog


class ATMGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("ATM Machine")
        self.root.geometry("350x300")
        self.root.resizable(False, False)

        self.pin = None
        self.balance = 0.0

        self.create_widgets()

    def create_widgets(self):
        tk.Label(self.root, text="Welcome to the ATM", font=("Arial", 16, "bold")).pack(pady=10)

        tk.Button(self.root, text="Create PIN", width=25, command=self.create_pin).pack(pady=5)
        tk.Button(self.root, text="Deposit Money", width=25, command=self.deposit).pack(pady=5)
        tk.Button(self.root, text="Withdraw Money", width=25, command=self.withdraw).pack(pady=5)
        tk.Button(self.root, text="Check Balance", width=25, command=self.check_balance).pack(pady=5)
        tk.Button(self.root, text="Exit", width=25, command=self.root.quit).pack(pady=20)

    def create_pin(self):
        pin = simpledialog.askstring("Create PIN", "Enter a new 4-digit PIN:", show='*')
        if pin and pin.isdigit() and len(pin) == 4:
            self.pin = pin
            messagebox.showinfo("Success", "PIN created successfully.")
        else:
            messagebox.showerror("Error", "Invalid PIN. Enter a 4-digit number.")

    def verify_pin(self):
        if self.pin is None:
            messagebox.showwarning("Warning", "Please create a PIN first.")
            return False
        entered = simpledialog.askstring("Verify PIN", "Enter your PIN:", show='*')
        if entered == self.pin:
            return True
        else:
            messagebox.showerror("Error", "Incorrect PIN.")
            return False

    def deposit(self):
        if not self.verify_pin():
            return
        try:
            amount = float(simpledialog.askstring("Deposit", "Enter amount to deposit:"))
            if amount <= 0:
                raise ValueError
            self.balance += amount
            messagebox.showinfo("Success", f"Deposited ₹{amount:.2f}\nNew Balance: ₹{self.balance:.2f}")
        except (TypeError, ValueError):
            messagebox.showerror("Error", "Invalid amount entered.")

    def withdraw(self):
        if not self.verify_pin():
            return
        try:
            amount = float(simpledialog.askstring("Withdraw", "Enter amount to withdraw:"))
            if amount <= 0:
                raise ValueError
            if amount > self.balance:
                messagebox.showwarning("Warning", "Insufficient balance.")
                return
            self.balance -= amount
            messagebox.showinfo("Success", f"Withdrawn ₹{amount:.2f}\nRemaining Balance: ₹{self.balance:.2f}")
        except (TypeError, ValueError):
            messagebox.showerror("Error", "Invalid amount entered.")

    def check_balance(self):
        if self.verify_pin():
            messagebox.showinfo("Balance", f"Your current balance is ₹{self.balance:.2f}")


# Run the app
if __name__ == "__main__":
    root = tk.Tk()
    app = ATMGUI(root)
    root.mainloop()
