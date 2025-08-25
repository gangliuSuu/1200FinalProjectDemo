import tkinter as tk
from tkinter import messagebox

class InventoryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Grocery Inventory Manager")
        self.inventory = []  # list of dicts: [{"name": str, "qty": int}, ...]

        # --- Inputs ---
        tk.Label(root, text="Item Name:").grid(row=0, column=0, sticky="e", padx=4, pady=4)
        self.name_var = tk.StringVar()
        tk.Entry(root, textvariable=self.name_var, width=24).grid(row=0, column=1, sticky="w", padx=4, pady=4)

        tk.Label(root, text="Quantity:").grid(row=1, column=0, sticky="e", padx=4, pady=4)
        self.qty_var = tk.StringVar()
        tk.Entry(root, textvariable=self.qty_var, width=10).grid(row=1, column=1, sticky="w", padx=4, pady=4)

        # --- Buttons ---
        tk.Button(root, text="Add / Update", command=self.add_or_update).grid(row=0, column=2, padx=6, pady=4)
        tk.Button(root, text="Remove", command=self.remove_item).grid(row=1, column=2, padx=6, pady=4)
        tk.Button(root, text="Show Inventory", command=self.refresh_list).grid(row=2, column=0, columnspan=3, padx=6, pady=6, sticky="ew")

        # --- Sorting buttons ---
        tk.Button(root, text="Sort by Name (Bubble)", command=self.sort_by_name_bubble).grid(row=3, column=0, columnspan=3, padx=6, pady=2, sticky="ew")
        tk.Button(root, text="Sort by Quantity", command=self.sort_by_quantity).grid(row=4, column=0, columnspan=3, padx=6, pady=2, sticky="ew")

        # --- List display ---
        self.listbox = tk.Listbox(root, width=50, height=12)
        self.listbox.grid(row=5, column=0, columnspan=3, padx=6, pady=8, sticky="nsew")
        root.grid_rowconfigure(5, weight=1)
        root.grid_columnconfigure(1, weight=1)

        # Status
        self.status_var = tk.StringVar(value="Ready.")
        tk.Label(root, textvariable=self.status_var, anchor="w").grid(row=6, column=0, columnspan=3, sticky="ew", padx=6, pady=4)

    # --- Helper functions ---
    def add_or_update(self):
        name = self.name_var.get().strip()
        qty_str = self.qty_var.get().strip()

        # Decision #1: validate name and quantity are present and quantity is integer >= 0
        if not name:
            messagebox.showerror("Validation", "Item name cannot be empty.")
            return
        if not qty_str.isdigit():
            messagebox.showerror("Validation", "Quantity must be a non-negative integer.")
            return

        qty = int(qty_str)

        # Decision #2: update existing item if found, else add new
        for item in self.inventory:
            if item["name"].lower() == name.lower():
                item["qty"] = qty
                self.status_var.set(f"Updated '{name}' to quantity {qty}.")
                self.refresh_list()
                return

        self.inventory.append({"name": name, "qty": qty})
        self.status_var.set(f"Added '{name}' with quantity {qty}.")
        self.refresh_list()

    def remove_item(self):
        name = self.name_var.get().strip()
        if not name:
            messagebox.showerror("Validation", "Enter an item name to remove.")
            return

        # Decision: check if item exists before removal
        for i, item in enumerate(self.inventory):
            if item["name"].lower() == name.lower():
                del self.inventory[i]
                self.status_var.set(f"Removed '{name}'.")
                self.refresh_list()
                return

        messagebox.showinfo("Info", f"Item '{name}' not found.")

    def refresh_list(self):
        self.listbox.delete(0, tk.END)
        # Loop #1: iterate to display inventory
        for item in self.inventory:
            self.listbox.insert(tk.END, f"{item['name']} — {item['qty']}")

    def sort_by_name_bubble(self):
        # Loop #2: bubble sort (required by project)
        n = len(self.inventory)
        # Bubble sort by name (case-insensitive)
        for i in range(n):
            for j in range(0, n - i - 1):
                name_a = self.inventory[j]["name"].lower()
                name_b = self.inventory[j + 1]["name"].lower()
                if name_a > name_b:
                    # swap
                    self.inventory[j], self.inventory[j + 1] = self.inventory[j + 1], self.inventory[j]
        self.status_var.set("Sorted by name (bubble sort).")
        self.refresh_list()

    def sort_by_quantity(self):
        # A second sort method (built-in) by quantity ascending
        self.inventory = sorted(self.inventory, key=lambda x: x["qty"])
        self.status_var.set("Sorted by quantity.")
        self.refresh_list()

if __name__ == "__main__":
    root = tk.Tk()
    app = InventoryApp(root)
    root.mainloop()
