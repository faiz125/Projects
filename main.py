import customtkinter as ctk
import shop



db = shop.load()

def sell_pen():
    ok = shop.sell(db, "Blue pen", 1)
    left = db["items"]["Blue pen"]["qty"]
    label.configure(text=f"Sold. {left} left" if ok else "Out of stock")

def add_new():
    name = name_box.get().strip()
    try:
        price = int(price_box.get())
        qty = int(qty_box.get())
    except ValueError:
        label.configure(text="Price and quantity must be numbers")
        return
    if name == "" or price <= 0 or qty < 0:
        label.configure(text="Check name, price and quantity")
        return
    shop.add_item(db, name, price, qty)
    label.configure(text=f"Saved {name}")

app = ctk.CTk()
app.title("Shop Khata")
app.geometry("300x400")

label = ctk.CTkLabel(app, text="Ready")
label.pack(pady=20)

name_box = ctk.CTkEntry(app, placeholder_text="Item name")
name_box.pack(pady=5)

price_box = ctk.CTkEntry(app, placeholder_text="Price")
price_box.pack(pady=5)

qty_box = ctk.CTkEntry(app, placeholder_text="Quantity")
qty_box.pack(pady=5)

ctk.CTkButton(app, text="Sell 1 Blue pen", command=sell_pen).pack()

ctk.CTkButton(app, text="Add item", command=add_new).pack(pady=10)

app.mainloop()

