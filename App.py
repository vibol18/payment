import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os
from datetime import datetime

FILENAME = "products.csv"
RECEIPT_FILE = "receipt.txt"

products_db = {
    "1001": ("Coca Cola", 1.5),
    "1002": ("Water", 0.5),
    "1003": ("Pepsi", 1.2),
}

grand_total = 0

# CSV setup
if not os.path.exists(FILENAME):
    with open(FILENAME, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Barcode", "Product Name", "Price", "Quantity", "Total"])

def scan_barcode(event=None):
    code = entry_barcode.get()
    if code in products_db:
        name, price = products_db[code]
        entry_name.delete(0, tk.END)
        entry_price.delete(0, tk.END)
        entry_name.insert(0, name)
        entry_price.insert(0, price)
        entry_qty.focus()

def add_product():
    global grand_total

    barcode = entry_barcode.get()
    name = entry_name.get()
    price = float(entry_price.get())
    qty = int(entry_qty.get())

    total = price * qty
    grand_total += total

    tree.insert("", tk.END, values=(barcode, name, price, qty, total))
    label_total.config(text=f"Grand Total: ${grand_total:.2f}")

    with open(FILENAME, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([barcode, name, price, qty, total])

    entry_barcode.delete(0, tk.END)
    entry_name.delete(0, tk.END)
    entry_price.delete(0, tk.END)
    entry_qty.delete(0, tk.END)

def search_product():
    keyword = entry_search.get().lower()
    for item in tree.get_children():
        tree.delete(item)

    with open(FILENAME, "r") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            if keyword in row[0].lower() or keyword in row[1].lower():
                tree.insert("", tk.END, values=row)

def print_receipt():
    with open(RECEIPT_FILE, "w") as f:
        f.write("====== RECEIPT ======\n")
        f.write(datetime.now().strftime("%Y-%m-%d %H:%M:%S\n\n"))

        for row in tree.get_children():
            item = tree.item(row)["values"]
            f.write(f"{item[1]} x{item[3]} = ${item[4]}\n")

        f.write("\n----------------------\n")
        f.write(f"TOTAL: ${grand_total:.2f}\n")
        f.write("Thank you!\n")

    messagebox.showinfo("Receipt", "Receipt printed to receipt.txt")

# UI
root = tk.Tk()
root.title("Python POS System")
root.geometry("800x500")

# Input
frame = tk.Frame(root)
frame.pack(pady=5)

tk.Label(frame, text="Barcode").grid(row=0, column=0)
entry_barcode = tk.Entry(frame)
entry_barcode.grid(row=0, column=1)
entry_barcode.bind("<Return>", scan_barcode)

tk.Label(frame, text="Name").grid(row=0, column=2)
entry_name = tk.Entry(frame)
entry_name.grid(row=0, column=3)

tk.Label(frame, text="Price").grid(row=0, column=4)
entry_price = tk.Entry(frame)
entry_price.grid(row=0, column=5)

tk.Label(frame, text="Qty").grid(row=0, column=6)
entry_qty = tk.Entry(frame, width=5)
entry_qty.grid(row=0, column=7)

tk.Button(frame, text="Add", command=add_product,
          bg="green", fg="white").grid(row=0, column=8, padx=10)

# Search
tk.Label(root, text="Search").pack()
entry_search = tk.Entry(root)
entry_search.pack()
tk.Button(root, text="Search", command=search_product).pack()

# Table
columns = ("Barcode", "Name", "Price", "Qty", "Total")
tree = ttk.Treeview(root, columns=columns, show="headings")
tree.pack(fill=tk.BOTH, expand=True)

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, anchor="center")

# Total
label_total = tk.Label(root, text="Grand Total: $0.00",
                       font=("Arial", 14, "bold"))
label_total.pack()

tk.Button(root, text="Print Receipt",
          command=print_receipt, bg="blue", fg="white").pack(pady=5)

root.mainloop()