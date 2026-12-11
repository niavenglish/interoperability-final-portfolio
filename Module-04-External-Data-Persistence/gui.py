
import tkinter as tk
from tkinter import messagebox
import requests
import re
from decimal import Decimal, InvalidOperation

API_URL = "http://127.0.0.1:5000/purchases"

def submit_purchase():
    product_id = product_id_entry.get().strip()
    description = description_entry.get().strip()
    customer_name = name_entry.get().strip()
    email = email_entry.get().strip()
    price_text = price_entry.get().strip()

    if not all([product_id, description, customer_name, email, price_text]):
        messagebox.showerror("Error", "Please complete all fields.")
        return

    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        messagebox.showerror("Error", "Enter a valid email address.")
        return

    try:
        price = Decimal(price_text)
        if (not price.is_finite() or price <= 0 or price > 1000
                or price.as_tuple().exponent < -2):
            raise ValueError
    except (InvalidOperation, ValueError):
        messagebox.showerror(
            "Error", "Enter a price from $0.01 to $1000.00."
        )
        return

    purchase = {
        "product_id": product_id,
        "description": description,
        "customer_name": customer_name,
        "email": email,
        "price": float(price),
        "is_online": online_var.get()
    }

    try:
        response = requests.post(
            API_URL, json=purchase, timeout=5
        )
        result = response.json()

        if response.ok:
            messagebox.showinfo(
                "Success", result["message"]
            )
        else:
            messagebox.showerror(
                "API Error", result.get("error", "Request failed")
            )

    except requests.exceptions.RequestException:
        messagebox.showerror(
            "Connection Error",
            "Could not connect to the Flask API."
        )
    except ValueError:
        messagebox.showerror(
            "Error", "Invalid response from the server."
        )


root = tk.Tk()
root.title("Purchase Information Form")
root.geometry("420x440")

tk.Label(root, text="Purchase Information",
         font=("Arial", 16, "bold")).pack(pady=15)

def create_field(label):
    tk.Label(root, text=label).pack()
    entry = tk.Entry(root, width=40)
    entry.pack(pady=5)
    return entry

product_id_entry = create_field("Product ID")
description_entry = create_field("Description")
name_entry = create_field("Customer Name")
email_entry = create_field("Email Address")
price_entry = create_field("Price ($)")

online_var = tk.BooleanVar(value=False)

tk.Checkbutton(
    root,
    text="Online Purchase (unchecked = In-Store)",
    variable=online_var
).pack(pady=10)

tk.Button(
    root,
    text="Submit Purchase",
    command=submit_purchase,
    bg="green",
    fg="white",
    width=20
).pack(pady=15)

root.mainloop()
