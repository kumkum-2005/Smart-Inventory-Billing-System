import tkinter as tk
from tkinter import messagebox

from database.db_connection import create_connection
from utils.password_utils import verify_password
from modules.dashboard import launch_dashboard

BG = "#0F172A"
CARD = "#1E293B"
ACCENT = "#14B8A6"
WHITE = "#FFFFFF"
GRAY = "#94A3B8"


def launch_login():

    root = tk.Tk()

    root.title("Smart Inventory | Admin Login")
    root.geometry("1000x750")
    root.configure(bg=BG)
    root.resizable(False, False)

    # Main Container
    container = tk.Frame(root, bg=BG)
    container.pack(expand=True)

    # Login Card
    card = tk.Frame(
        container,
        bg=CARD,
        width=480,
        height=680
    )

    card.pack()
    card.pack_propagate(False)

    # Logo / Title
    tk.Label(
        card,
        text="📦",
        font=("Arial", 40),
        bg=CARD,
        fg=WHITE
    ).pack(pady=(35, 5))

    tk.Label(
        card,
        text="SMART INVENTORY",
        font=("Arial", 22, "bold"),
        bg=CARD,
        fg=WHITE
    ).pack()

    tk.Label(
        card,
        text="BILLING MANAGEMENT SYSTEM",
        font=("Arial", 10, "bold"),
        bg=CARD,
        fg=ACCENT
    ).pack(pady=5)

    tk.Label(
        card,
        text="Admin Login",
        font=("Arial", 18, "bold"),
        bg=CARD,
        fg=WHITE
    ).pack(pady=(25, 15))

    # Username
    tk.Label(
        card,
        text="Username",
        font=("Arial", 11),
        bg=CARD,
        fg=GRAY
    ).pack(anchor="w", padx=55)

    username_entry = tk.Entry(
        card,
        font=("Arial", 13),
        width=30,
        bd=0,
        bg="#334155",
        fg=WHITE,
        insertbackground=WHITE
    )

    username_entry.pack(pady=8, ipady=10)

    # Password
    tk.Label(
        card,
        text="Password",
        font=("Arial", 11),
        bg=CARD,
        fg=GRAY
    ).pack(anchor="w", padx=55, pady=(10, 0))

    password_entry = tk.Entry(
        card,
        font=("Arial", 13),
        width=30,
        bd=0,
        bg="#334155",
        fg=WHITE,
        show="*",
        insertbackground=WHITE
    )

    password_entry.pack(pady=8, ipady=10)

    # Show Password
    show_var = tk.BooleanVar(value=False)

    def toggle_password():

        if show_var.get():
            password_entry.config(show="")
        else:
            password_entry.config(show="*")

    tk.Checkbutton(
        card,
        text="Show Password",
        variable=show_var,
        command=toggle_password,
        bg=CARD,
        fg=GRAY,
        selectcolor=CARD,
        activebackground=CARD,
        activeforeground=WHITE
    ).pack(anchor="w", padx=55)

    # Login Function
    def login():

        username = username_entry.get().strip()
        password = password_entry.get()

        if not username or not password:

            messagebox.showwarning(
                "Input Error",
                "Please enter username and password."
            )

            return

        connection = create_connection()

        if connection is None:

            messagebox.showerror(
                "Database Error",
                "Unable to connect to database."
            )

            return

        cursor = None

        try:

            cursor = connection.cursor()

            query = """
            SELECT user_id, username, password, role
            FROM users
            WHERE username = %s
            """

            cursor.execute(query, (username,))

            user = cursor.fetchone()

            if user and verify_password(password, user[2]):

                if user[3] != "admin":

                    messagebox.showerror(
                        "Access Denied",
                        "Admin access required."
                    )

                    return

                from modules.dashboard import launch_dashboard

                root.destroy()
                launch_dashboard(user[1])
                return

            else:

                messagebox.showerror(
                    "Login Failed",
                    "Invalid username or password!"
                )

                password_entry.delete(0, tk.END)

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

        finally:

            if cursor:
                cursor.close()

            connection.close()

    
    # Login Button
    login_button = tk.Button(
        card,
        text="LOGIN",
        font=("Arial", 16, "bold"),
        bg=ACCENT,
        fg=WHITE,
        activebackground="#0D9488",
        activeforeground=WHITE,
        cursor="hand2",
        bd=0,
        command=login,
        height=2
    )

    login_button.pack(
        fill="x",
        padx=55,
        pady=(25, 20)
  )

    

    # Successful Login Window
    def show_welcome(username):

        for widget in root.winfo_children():
            widget.destroy()

        welcome_frame = tk.Frame(root, bg=BG)
        welcome_frame.pack(expand=True)

        tk.Label(
            welcome_frame,
            text="LOGIN SUCCESSFUL!",
            font=("Arial", 26, "bold"),
            bg=BG,
            fg=ACCENT
        ).pack(pady=20)

        tk.Label(
            welcome_frame,
            text=f"Welcome, {username}",
            font=("Arial", 20),
            bg=BG,
            fg=WHITE
        ).pack(pady=10)

        tk.Label(
            welcome_frame,
            text="Your Admin Dashboard will be available in Step 6.",
            font=("Arial", 12),
            bg=BG,
            fg=GRAY
        ).pack(pady=15)

        tk.Button(
            welcome_frame,
            text="EXIT",
            font=("Arial", 12, "bold"),
            bg=ACCENT,
            fg=WHITE,
            width=15,
            command=root.destroy
        ).pack(pady=20)

    password_entry.bind("<Return>", lambda event: login())

    username_entry.focus()

    root.mainloop()