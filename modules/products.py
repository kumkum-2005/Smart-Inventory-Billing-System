import tkinter as tk
from tkinter import ttk, messagebox
from database.db_connection import create_connection

BG = "#0F172A"
CARD = "#1E293B"
ACCENT = "#14B8A6"
WHITE = "#FFFFFF"
GRAY = "#94A3B8"


def launch_products(parent):

    root = tk.Toplevel(parent)
    root.title("Smart Inventory | Product Management")
    root.geometry("1150x700")
    root.configure(bg=BG)
    root.minsize(950, 600)

    selected_product_id = None
    category_map = {}

    # Heading
    tk.Label(
        root,
        text="PRODUCT MANAGEMENT",
        font=("Arial", 24, "bold"),
        bg=BG,
        fg=WHITE
    ).pack(pady=20)

    # Form
    form = tk.Frame(root, bg=CARD)
    form.pack(fill="x", padx=25, pady=10)

    tk.Label(
        form, text="Product Name",
        bg=CARD, fg=WHITE
    ).grid(row=0, column=0, padx=10, pady=10)

    name_entry = tk.Entry(form, font=("Arial", 11), width=22)
    name_entry.grid(row=0, column=1, padx=10, pady=10)

    tk.Label(
        form, text="Category",
        bg=CARD, fg=WHITE
    ).grid(row=0, column=2, padx=10, pady=10)

    category_combo = ttk.Combobox(
        form, state="readonly", width=20
    )
    category_combo.grid(row=0, column=3, padx=10, pady=10)

    tk.Label(
        form, text="Price",
        bg=CARD, fg=WHITE
    ).grid(row=1, column=0, padx=10, pady=10)

    price_entry = tk.Entry(form, font=("Arial", 11), width=22)
    price_entry.grid(row=1, column=1, padx=10, pady=10)

    tk.Label(
        form, text="Quantity",
        bg=CARD, fg=WHITE
    ).grid(row=1, column=2, padx=10, pady=10)

    quantity_entry = tk.Entry(form, font=("Arial", 11), width=22)
    quantity_entry.grid(row=1, column=3, padx=10, pady=10)

    tk.Label(
        form, text="GST (%)",
        bg=CARD, fg=WHITE
    ).grid(row=2, column=0, padx=10, pady=10)

    gst_entry = tk.Entry(form, font=("Arial", 11), width=22)
    gst_entry.grid(row=2, column=1, padx=10, pady=10)

    # Table
    table_frame = tk.Frame(root, bg=BG)
    table_frame.pack(fill="both", expand=True, padx=25, pady=15)

    columns = (
        "ID", "Name", "Category",
        "Price", "Quantity", "GST"
    )

    tree = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings"
    )

    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, anchor="center", width=140)

    tree.pack(fill="both", expand=True)

    # Load categories
    def load_categories():

        connection = create_connection()

        if connection is None:
            return

        try:
            cursor = connection.cursor()
            cursor.execute(
                "SELECT category_id, category_name FROM categories"
            )

            rows = cursor.fetchall()

            category_map.clear()

            for category_id, category_name in rows:
                category_map[category_name] = category_id

            category_combo["values"] = list(category_map.keys())

        except Exception as e:
            messagebox.showerror("Database Error", str(e))

        finally:
            cursor.close()
            connection.close()

    # Load products
    def load_products():

        for row in tree.get_children():
            tree.delete(row)

        connection = create_connection()

        if connection is None:
            return

        try:
            cursor = connection.cursor()

            query = """
                SELECT p.product_id, p.product_name,
                       c.category_name, p.price,
                       p.quantity, p.gst
                FROM products p
                LEFT JOIN categories c
                ON p.category_id = c.category_id
                ORDER BY p.product_id DESC
            """

            cursor.execute(query)

            for row in cursor.fetchall():
                tree.insert("", "end", values=row)

        except Exception as e:
            messagebox.showerror("Database Error", str(e))

        finally:
            cursor.close()
            connection.close()

    # Clear form
    def clear_form():

        nonlocal selected_product_id
        selected_product_id = None

        name_entry.delete(0, tk.END)
        price_entry.delete(0, tk.END)
        quantity_entry.delete(0, tk.END)
        gst_entry.delete(0, tk.END)
        category_combo.set("")

        tree.selection_remove(tree.selection())

    # Validate form
    def get_form_data():

        name = name_entry.get().strip()
        category = category_combo.get()

        if not name or not category:
            messagebox.showwarning(
                "Missing Details",
                "Enter product name and select category."
            )
            return None

        try:
            price = float(price_entry.get())
            quantity = int(quantity_entry.get())
            gst = float(gst_entry.get() or 0)

            if price < 0 or quantity < 0 or gst < 0 or gst > 100:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Enter valid price, quantity and GST (0–100)."
            )
            return None

        return (
            name,
            category_map[category],
            price,
            quantity,
            gst
        )

    # Add product
    def add_product():

        data = get_form_data()

        if data is None:
            return

        connection = create_connection()

        if connection is None:
            return

        try:
            cursor = connection.cursor()

            query = """
                INSERT INTO products
                (product_name, category_id, price, quantity, gst)
                VALUES (%s, %s, %s, %s, %s)
            """

            cursor.execute(query, data)
            connection.commit()

            messagebox.showinfo(
                "Success",
                "Product added successfully!"
            )

            clear_form()
            load_products()

        except Exception as e:
            connection.rollback()
            messagebox.showerror("Error", str(e))

        finally:
            cursor.close()
            connection.close()

    # Select product
    def select_product(event):

        nonlocal selected_product_id

        selected = tree.selection()

        if not selected:
            return

        values = tree.item(selected[0], "values")

        selected_product_id = int(values[0])

        name_entry.delete(0, tk.END)
        name_entry.insert(0, values[1])

        category_combo.set(values[2] or "")

        price_entry.delete(0, tk.END)
        price_entry.insert(0, values[3])

        quantity_entry.delete(0, tk.END)
        quantity_entry.insert(0, values[4])

        gst_entry.delete(0, tk.END)
        gst_entry.insert(0, values[5])

    tree.bind("<<TreeviewSelect>>", select_product)

    # Update product
    def update_product():

        if selected_product_id is None:
            messagebox.showwarning(
                "Select Product",
                "Please select a product first."
            )
            return

        data = get_form_data()

        if data is None:
            return

        connection = create_connection()

        if connection is None:
            return

        try:
            cursor = connection.cursor()

            query = """
                UPDATE products
                SET product_name=%s,
                    category_id=%s,
                    price=%s,
                    quantity=%s,
                    gst=%s
                WHERE product_id=%s
            """

            cursor.execute(query, data + (selected_product_id,))
            connection.commit()

            messagebox.showinfo(
                "Success",
                "Product updated successfully!"
            )

            clear_form()
            load_products()

        except Exception as e:
            connection.rollback()
            messagebox.showerror("Error", str(e))

        finally:
            cursor.close()
            connection.close()

    # Delete product
    def delete_product():

        if selected_product_id is None:
            messagebox.showwarning(
                "Select Product",
                "Please select a product first."
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this product?"
        )

        if not confirm:
            return

        connection = create_connection()

        if connection is None:
            return

        try:
            cursor = connection.cursor()

            cursor.execute(
                "DELETE FROM products WHERE product_id=%s",
                (selected_product_id,)
            )

            connection.commit()

            messagebox.showinfo(
                "Success",
                "Product deleted successfully!"
            )

            clear_form()
            load_products()

        except Exception as e:
            connection.rollback()
            messagebox.showerror(
                "Delete Failed",
                "This product may already be used in a sale.\n" + str(e)
            )

        finally:
            cursor.close()
            connection.close()

    # Search products
    search_frame = tk.Frame(root, bg=BG)
    search_frame.pack(fill="x", padx=25)

    search_entry = tk.Entry(search_frame, font=("Arial", 12), width=30)
    search_entry.pack(side="left", padx=5)

    def search_products():

        keyword = search_entry.get().strip()

        for row in tree.get_children():
            tree.delete(row)

        connection = create_connection()

        if connection is None:
            return

        try:
            cursor = connection.cursor()

            query = """
                SELECT p.product_id, p.product_name,
                       c.category_name, p.price,
                       p.quantity, p.gst
                FROM products p
                LEFT JOIN categories c
                ON p.category_id = c.category_id
                WHERE p.product_name LIKE %s
                ORDER BY p.product_id DESC
            """

            cursor.execute(query, (f"%{keyword}%",))

            for row in cursor.fetchall():
                tree.insert("", "end", values=row)

        except Exception as e:
            messagebox.showerror("Search Error", str(e))

        finally:
            cursor.close()
            connection.close()

    # Buttons
    button_frame = tk.Frame(root, bg=BG)
    button_frame.pack(pady=15)

    buttons = [
        ("ADD PRODUCT", add_product, ACCENT),
        ("UPDATE PRODUCT", update_product, "#2563EB"),
        ("DELETE PRODUCT", delete_product, "#DC2626"),
        ("CLEAR", clear_form, "#64748B")
    ]

    for text, command, color in buttons:

        tk.Button(
            button_frame,
            text=text,
            font=("Arial", 10, "bold"),
            bg=color,
            fg=WHITE,
            activeforeground=WHITE,
            bd=0,
            cursor="hand2",
            command=command
        ).pack(side="left", padx=8, ipadx=12, ipady=9)

    tk.Button(
        search_frame,
        text="SEARCH",
        command=search_products,
        bg=ACCENT,
        fg=WHITE,
        bd=0,
        cursor="hand2"
    ).pack(side="left", padx=5, ipadx=10, ipady=5)

    tk.Button(
        search_frame,
        text="REFRESH",
        command=load_products,
        bg="#2563EB",
        fg=WHITE,
        bd=0,
        cursor="hand2"
    ).pack(side="left", padx=5, ipadx=10, ipady=5)

    load_categories()
    load_products()