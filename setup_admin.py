import tkinter as tk
from tkinter import messagebox

from database.db_connection import create_connection
from utils.password_utils import hash_password


# Colors
BG = "#0F172A"
CARD = "#1E293B"
ACCENT = "#14B8A6"
WHITE = "#FFFFFF"
GRAY = "#94A3B8"


def create_admin_window():

    root = tk.Tk()

    root.title("Admin Registration | Smart Inventory")
    root.geometry("600x750")
    root.configure(bg=BG)
    root.resizable(False, False)

    # Main Card
    card = tk.Frame(root, bg=CARD)
    card.place(relx=0.5, rely=0.5, anchor="center",
               width=480, height=680)

    # Heading
    tk.Label(
        card,
        text="📦",
        font=("Arial", 38),
        bg=CARD,
        fg=WHITE
    ).pack(pady=(25, 5))

    tk.Label(
        card,
        text="CREATE ADMIN ACCOUNT",
        font=("Arial", 19, "bold"),
        bg=CARD,
        fg=WHITE
    ).pack(pady=5)

    tk.Label(
        card,
        text="Smart Inventory & Billing Management",
        font=("Arial", 10),
        bg=CARD,
        fg=GRAY
    ).pack(pady=(0, 25))

    # Username
    tk.Label(
        card,
        text="Username",
        font=("Arial", 11, "bold"),
        bg=CARD,
        fg=GRAY
    ).pack(anchor="w", padx=45)

    username_entry = tk.Entry(
        card,
        font=("Arial", 12),
        bg="#334155",
        fg=WHITE,
        insertbackground=WHITE,
        bd=0
    )

    username_entry.pack(fill="x", padx=45, ipady=10, pady=8)

    # Password
    tk.Label(
        card,
        text="Password",
        font=("Arial", 11, "bold"),
        bg=CARD,
        fg=GRAY
    ).pack(anchor="w", padx=45, pady=(10, 0))

    password_entry = tk.Entry(
        card,
        font=("Arial", 12),
        bg="#334155",
        fg=WHITE,
        insertbackground=WHITE,
        show="*",
        bd=0
    )

    password_entry.pack(fill="x", padx=45, ipady=10, pady=8)

    # Confirm Password
    tk.Label(
        card,
        text="Confirm Password",
        font=("Arial", 11, "bold"),
        bg=CARD,
        fg=GRAY
    ).pack(anchor="w", padx=45, pady=(10, 0))

    confirm_entry = tk.Entry(
        card,
        font=("Arial", 12),
        bg="#334155",
        fg=WHITE,
        insertbackground=WHITE,
        show="*",
        bd=0
    )

    confirm_entry.pack(fill="x", padx=45, ipady=10, pady=8)

    # Show Password
    show_var = tk.BooleanVar()

    def toggle_password():

        if show_var.get():
            password_entry.config(show="")
            confirm_entry.config(show="")
        else:
            password_entry.config(show="*")
            confirm_entry.config(show="*")

    tk.Checkbutton(
        card,
        text="Show Password",
        variable=show_var,
        command=toggle_password,
        bg=CARD,
        fg=GRAY,
        selectcolor=CARD,
        activebackground=CARD
    ).pack(anchor="w", padx=45, pady=5)

    # Submit Function
    def submit():

        username = username_entry.get().strip()
        password = password_entry.get()
        confirm = confirm_entry.get()

        if not username or not password or not confirm:
            messagebox.showwarning(
                "Missing Details",
                "Please fill all fields."
            )
            return

        if password != confirm:
            messagebox.showerror(
                "Password Error",
                "Passwords do not match!"
            )
            return

        if len(password) < 8:
            messagebox.showwarning(
                "Weak Password",
                "Password must contain at least 8 characters."
            )
            return

        connection = create_connection()

        if connection is None:
            messagebox.showerror(
                "Database Error",
                "Unable to connect to MySQL."
            )
            return

        cursor = connection.cursor()

        try:

            hashed_password = hash_password(password)

            query = """
                INSERT INTO users (username, password, role)
                VALUES (%s, %s, %s)
            """

            cursor.execute(
                query,
                (username, hashed_password, "admin")
            )

            connection.commit()

            messagebox.showinfo(
                "Success",
                "Admin Account Created Successfully!"
            )

            root.destroy()

        except Exception as e:

            connection.rollback()

            messagebox.showerror(
                "Registration Failed",
                f"Unable to create account.\n{e}"
            )

        finally:

            cursor.close()
            connection.close()

   
    # Submit Button
    submit_button = tk.Button(
        card,
        text="SUBMIT",
        font=("Arial", 16, "bold"),
        bg=ACCENT,
        fg=WHITE,
        activebackground="#0D9488",
        activeforeground=WHITE,
        cursor="hand2",
        bd=0,
        command=submit,
        height=2
    )

    submit_button.pack(
        fill="x",
        padx=45,
        pady=(20, 25)
   )

    username_entry.focus()

    root.mainloop()


if __name__ == "__main__":
    create_admin_window()