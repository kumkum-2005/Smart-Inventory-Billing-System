import tkinter as tk
from tkinter import messagebox

BG = "#0F172A"
SIDEBAR = "#111827"
CARD = "#1E293B"
ACCENT = "#14B8A6"
WHITE = "#FFFFFF"
GRAY = "#94A3B8"


def launch_dashboard(username):

    root = tk.Tk()
    root.title("Smart Inventory | Admin Dashboard")
    root.geometry("1200x750")
    root.minsize(1000, 650)
    root.configure(bg=BG)

    # SIDEBAR - Logo and Admin only
    sidebar = tk.Frame(root, bg=SIDEBAR, width=280)
    sidebar.pack(side="left", fill="y")
    sidebar.pack_propagate(False)

    tk.Label(
        sidebar,
        text="SMART INVENTORY",
        font=("Arial", 19, "bold"),
        bg=SIDEBAR,
        fg=ACCENT
    ).pack(pady=40)

    tk.Label(
        sidebar,
        text=f"Admin: {username}",
        font=("Arial", 12),
        bg=SIDEBAR,
        fg=GRAY
    ).pack(pady=15)

    # MAIN AREA
    main = tk.Frame(root, bg=BG)
    main.pack(side="right", fill="both", expand=True)

    # HEADER
    header = tk.Frame(main, bg=BG)
    header.pack(fill="x", padx=30, pady=25)

    tk.Label(
        header,
        text="Admin Dashboard",
        font=("Arial", 25, "bold"),
        bg=BG,
        fg=WHITE
    ).pack(side="left")

    tk.Button(
        header,
        text="LOGOUT",
        font=("Arial", 11, "bold"),
        bg="#EF4444",
        fg=WHITE,
        activebackground="#DC2626",
        bd=0,
        cursor="hand2",
        command=lambda: logout(root)
    ).pack(side="right", ipadx=20, ipady=10)

    tk.Label(
        main,
        text="Welcome to Smart Inventory Management System",
        font=("Arial", 12),
        bg=BG,
        fg=GRAY
    ).pack(anchor="w", padx=30)

    # STATISTICS CARDS
    stats_frame = tk.Frame(main, bg=BG)
    stats_frame.pack(fill="x", padx=20, pady=30)

    stats = [
        ("TOTAL PRODUCTS", "0", "#2563EB"),
        ("TOTAL CUSTOMERS", "0", "#7C3AED"),
        ("TOTAL SALES", "₹0", "#059669"),
        ("LOW STOCK ALERTS", "0", "#DC2626")
    ]

    for title, value, color in stats:

        card = tk.Frame(
            stats_frame,
            bg=CARD,
            height=150
        )

        card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=10
        )

        card.pack_propagate(False)

        tk.Label(
            card,
            text=title,
            font=("Arial", 10, "bold"),
            bg=CARD,
            fg=GRAY
        ).pack(pady=(30, 10))

        tk.Label(
            card,
            text=value,
            font=("Arial", 26, "bold"),
            bg=CARD,
            fg=color
        ).pack()

    # RECENT ACTIVITY
    activity = tk.Frame(main, bg=CARD)
    activity.pack(
        fill="both",
        expand=True,
        padx=30,
        pady=10
    )

    tk.Label(
        activity,
        text="Recent Activity",
        font=("Arial", 18, "bold"),
        bg=CARD,
        fg=WHITE
    ).pack(anchor="w", padx=25, pady=25)

    tk.Label(
        activity,
        text="No recent transactions available.",
        font=("Arial", 12),
        bg=CARD,
        fg=GRAY
    ).pack(anchor="w", padx=25)

    root.mainloop()


def logout(root):

    if messagebox.askyesno(
        "Logout",
        "Are you sure you want to logout?"
    ):
        root.destroy()