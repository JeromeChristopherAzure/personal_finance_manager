import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime

from .models import FinanceManager

CATEGORIES = ["Salary", "Food", "Rent", "Travel", "Shopping", "Bills", "Others"]


class App(tk.Tk):
    def __init__(self, finance_manager: FinanceManager):
        super().__init__()
        self.title("Personal Finance Manager")
        self.geometry("1000x680")
        self.resizable(False, False)

        self.fm = finance_manager
        self.current_user = None

        # Filters
        self.filter_year = None
        self.filter_month = None
        self.month_name_to_num = {
            "All": None,
            "Jan": 1,
            "Feb": 2,
            "Mar": 3,
            "Apr": 4,
            "May": 5,
            "Jun": 6,
            "Jul": 7,
            "Aug": 8,
            "Sep": 9,
            "Oct": 10,
            "Nov": 11,
            "Dec": 12,
        }

        # Background
        self.configure(bg="#0f172a")  # dark navy

        self.container = tk.Frame(self, bg="#0f172a")
        self.container.pack(fill="both", expand=True)

        self.show_login_screen()

    # ====== Small UI helpers ======
    def style_button(self, btn, base_bg, hover_bg):
        btn.configure(
            bg=base_bg,
            fg="white",
            activebackground=hover_bg,
            activeforeground="white",
            bd=0,
            relief="flat",
            cursor="hand2",
        )

        def on_enter(e):
            btn.configure(bg=hover_bg)

        def on_leave(e):
            btn.configure(bg=base_bg)

        btn.bind("<Enter>", on_enter)
        btn.bind("<Leave>", on_leave)

    # ====== Screen Switchers ======
    def clear_container(self):
        for widget in self.container.winfo_children():
            widget.destroy()

    def show_login_screen(self):
        self.clear_container()

        outer = tk.Frame(self.container, bg="#0f172a")
        outer.pack(fill="both", expand=True)

        card = tk.Frame(
            outer,
            bg="#020617",
            bd=0,
            relief="flat",
            highlightthickness=1,
            highlightbackground="#1f2937",
        )
        card.place(relx=0.5, rely=0.5, anchor="center", width=820, height=560)


        # -------- Left info panel --------
        info_frame = tk.Frame(card, bg="#020617")
        info_frame.pack(side="left", fill="both", expand=True, padx=(20, 10), pady=20)

        title = tk.Label(
            info_frame,
            text="Personal Finance Manager",
            font=("Segoe UI", 18, "bold"),
            bg="#020617",
            fg="#e5e7eb",
        )
        title.pack(anchor="w", pady=(10, 5))

        subtitle = tk.Label(
            info_frame,
            text="Track income, expenses, and savings\nwith clean analytics.",
            font=("Segoe UI", 10),
            bg="#020617",
            fg="#9ca3af",
            justify="left",
        )
        subtitle.pack(anchor="w", pady=(0, 20))

        for text in [
            "✔ Multi-user login with profile",
            "✔ Year & month wise reports",
            "✔ Category-wise expense analysis",
            "✔ One-click export to text report",
        ]:
            lbl = tk.Label(
                info_frame,
                text=text,
                font=("Segoe UI", 9),
                bg="#020617",
                fg="#9ca3af",
                justify="left",
            )
            lbl.pack(anchor="w", pady=2)

        tip = tk.Label(
            info_frame,
            text="\nTip: New here? Fill all details on the right and click Register.",
            font=("Segoe UI", 9, "italic"),
            bg="#020617",
            fg="#6b7280",
            justify="left",
        )
        tip.pack(anchor="w", pady=(10, 0))

        # -------- Right login/register form --------
        form_frame = tk.Frame(card, bg="#020617")
        form_frame.pack(side="right", fill="both", expand=True, padx=(10, 20), pady=20)

        form_title = tk.Label(
            form_frame,
            text="Login / Register",
            font=("Segoe UI", 14, "bold"),
            bg="#020617",
            fg="#e5e7eb",
        )
        form_title.pack(pady=(5, 10))

        # Username
        user_label = tk.Label(
            form_frame, text="Username", font=("Segoe UI", 10), bg="#020617", fg="#e5e7eb"
        )
        user_label.pack(anchor="w", padx=10)
        self.username_entry = tk.Entry(
            form_frame,
            font=("Segoe UI", 10),
            bd=0,
            relief="flat",
            bg="#020617",
            fg="#f9fafb",
            insertbackground="#f9fafb",
        )
        self.username_entry.pack(padx=10, fill="x", pady=(0, 8))
        tk.Frame(form_frame, height=1, bg="#1f2937").pack(fill="x", padx=10, pady=(0, 5))

        # Password + show toggle
        pass_label = tk.Label(
            form_frame, text="Password", font=("Segoe UI", 10), bg="#020617", fg="#e5e7eb"
        )
        pass_label.pack(anchor="w", padx=10)
        pass_row = tk.Frame(form_frame, bg="#020617")
        pass_row.pack(fill="x", padx=10, pady=(0, 0))

        self.password_entry = tk.Entry(
            pass_row,
            font=("Segoe UI", 10),
            bd=0,
            relief="flat",
            show="*",
            bg="#020617",
            fg="#f9fafb",
            insertbackground="#f9fafb",
        )
        self.password_entry.pack(side="left", fill="x", expand=True)

        self.show_password_var = tk.BooleanVar(value=False)

        def toggle_password():
            if self.show_password_var.get():
                self.password_entry.config(show="")
            else:
                self.password_entry.config(show="*")

        show_cb = tk.Checkbutton(
            pass_row,
            text="Show",
            variable=self.show_password_var,
            command=toggle_password,
            bg="#020617",
            fg="#9ca3af",
            selectcolor="#020617",
            activebackground="#020617",
            activeforeground="#f9fafb",
            font=("Segoe UI", 8),
            padx=5,
        )
        show_cb.pack(side="right")

        tk.Frame(form_frame, height=1, bg="#1f2937").pack(fill="x", padx=10, pady=(0, 5))

        # Extra info (registration)
        sep = tk.Label(
            form_frame,
            text="Extra details for registration",
            font=("Segoe UI", 9, "italic"),
            bg="#020617",
            fg="#6b7280",
        )
        sep.pack(anchor="w", padx=10, pady=(5, 3))

        # Full name
        name_label = tk.Label(
            form_frame, text="Full Name", font=("Segoe UI", 9), bg="#020617", fg="#e5e7eb"
        )
        name_label.pack(anchor="w", padx=10)
        self.entry_fullname = tk.Entry(
            form_frame,
            font=("Segoe UI", 9),
            bd=0,
            relief="flat",
            bg="#020617",
            fg="#f9fafb",
            insertbackground="#f9fafb",
        )
        self.entry_fullname.pack(padx=10, fill="x", pady=(0, 6))
        tk.Frame(form_frame, height=1, bg="#1f2937").pack(fill="x", padx=10, pady=(0, 3))

        # Email
        email_label = tk.Label(
            form_frame, text="Email", font=("Segoe UI", 9), bg="#020617", fg="#e5e7eb"
        )
        email_label.pack(anchor="w", padx=10)
        self.entry_email = tk.Entry(
            form_frame,
            font=("Segoe UI", 9),
            bd=0,
            relief="flat",
            bg="#020617",
            fg="#f9fafb",
            insertbackground="#f9fafb",
        )
        self.entry_email.pack(padx=10, fill="x", pady=(0, 6))
        tk.Frame(form_frame, height=1, bg="#1f2937").pack(fill="x", padx=10, pady=(0, 3))

        # Phone
        phone_label = tk.Label(
            form_frame, text="Phone", font=("Segoe UI", 9), bg="#020617", fg="#e5e7eb"
        )
        phone_label.pack(anchor="w", padx=10)
        self.entry_phone = tk.Entry(
            form_frame,
            font=("Segoe UI", 9),
            bd=0,
            relief="flat",
            bg="#020617",
            fg="#f9fafb",
            insertbackground="#f9fafb",
        )
        self.entry_phone.pack(padx=10, fill="x", pady=(0, 6))
        tk.Frame(form_frame, height=1, bg="#1f2937").pack(fill="x", padx=10, pady=(0, 8))

        # Remember me + helper text
        bottom_row = tk.Frame(form_frame, bg="#020617")
        bottom_row.pack(fill="x", padx=10, pady=(0, 8))

        self.remember_var = tk.BooleanVar(value=False)
        remember_cb = tk.Checkbutton(
            bottom_row,
            text="Remember me",
            variable=self.remember_var,
            bg="#020617",
            fg="#9ca3af",
            selectcolor="#020617",
            activebackground="#020617",
            activeforeground="#f9fafb",
            font=("Segoe UI", 8),
            padx=0,
        )
        remember_cb.pack(side="left")

        helper = tk.Label(
            form_frame,
            text="Existing user? Just enter username & password and click Login.\n"
                 "New user? Fill all fields and click Register.",
            font=("Segoe UI", 8),
            bg="#020617",
            fg="#6b7280",
            justify="left",
        )
        helper.pack(anchor="w", padx=10, pady=(0, 8))

        # Buttons frame
        btn_frame = tk.Frame(form_frame, bg="#020617")
        btn_frame.pack(pady=5, fill="x", padx=10)

        login_btn = tk.Button(
            btn_frame,
            text="Login",
            font=("Segoe UI", 10, "bold"),
            command=self.login,
            padx=20,
            pady=6,
        )
        login_btn.pack(side="left", expand=True, fill="x", padx=(0, 5))
        self.style_button(login_btn, "#22c55e", "#16a34a")

        register_btn = tk.Button(
            btn_frame,
            text="Register",
            font=("Segoe UI", 10, "bold"),
            command=self.register,
            padx=20,
            pady=6,
        )
        register_btn.pack(side="right", expand=True, fill="x", padx=(5, 0))
        self.style_button(register_btn, "#3b82f6", "#2563eb")

    def show_dashboard(self):
        self.clear_container()

        self.filter_year = None
        self.filter_month = None

        user_obj = self.fm.get_user(self.current_user)
        display_name = user_obj.full_name if user_obj and user_obj.full_name else self.current_user

        # Top bar
        top_bar = tk.Frame(self.container, bg="#020617", height=60)
        top_bar.pack(fill="x", side="top")

        welcome = tk.Label(
            top_bar,
            text=f"Welcome, {display_name}",
            font=("Segoe UI", 13, "bold"),
            bg="#020617",
            fg="#e5e7eb",
        )
        welcome.pack(side="left", padx=20, pady=10)

        if user_obj:
            sub = tk.Label(
                top_bar,
                text=f"{user_obj.email}  |  {user_obj.phone}",
                font=("Segoe UI", 9),
                bg="#020617",
                fg="#9ca3af",
            )
            sub.pack(side="left", padx=10)

        logout_btn = tk.Button(
            top_bar,
            text="Logout",
            font=("Segoe UI", 9, "bold"),
            command=self.logout,
            padx=12,
            pady=4,
        )
        logout_btn.pack(side="right", padx=20)
        self.style_button(logout_btn, "#ef4444", "#b91c1c")

        # Content area
        content = tk.Frame(self.container, bg="#0f172a")
        content.pack(fill="both", expand=True)

        # Left side
        left_frame = tk.Frame(content, bg="#0f172a")
        left_frame.pack(side="left", fill="y", padx=20, pady=20)

        # Summary Card
        self.summary_card = tk.Frame(left_frame, bg="#020617", bd=0, relief="flat")
        self.summary_card.pack(fill="x", pady=(0, 15))

        self.lbl_income = tk.Label(
            self.summary_card,
            text="Total Income: ₹0",
            font=("Segoe UI", 11, "bold"),
            bg="#020617",
            fg="#4ade80",
        )
        self.lbl_income.pack(anchor="w", padx=15, pady=(12, 4))

        self.lbl_expense = tk.Label(
            self.summary_card,
            text="Total Expense: ₹0",
            font=("Segoe UI", 11, "bold"),
            bg="#020617",
            fg="#f97373",
        )
        self.lbl_expense.pack(anchor="w", padx=15, pady=4)

        self.lbl_balance = tk.Label(
            self.summary_card,
            text="Balance: ₹0",
            font=("Segoe UI", 11, "bold"),
            bg="#020617",
            fg="#38bdf8",
        )
        self.lbl_balance.pack(anchor="w", padx=15, pady=(4, 10))

        self.lbl_breakdown = tk.Label(
            self.summary_card,
            text="",
            font=("Segoe UI", 9),
            bg="#020617",
            fg="#9ca3af",
            justify="left",
        )
        self.lbl_breakdown.pack(anchor="w", padx=15, pady=(0, 12))

        # Quick filter buttons
        quick_frame = tk.Frame(left_frame, bg="#0f172a")
        quick_frame.pack(fill="x", pady=(0, 10))

        btn_all = tk.Button(
            quick_frame,
            text="All Time",
            font=("Segoe UI", 9),
            command=self.filter_all,
            padx=8,
            pady=4,
        )
        btn_all.pack(side="left", padx=3)
        self.style_button(btn_all, "#374151", "#4b5563")

        btn_this_year = tk.Button(
            quick_frame,
            text="This Year",
            font=("Segoe UI", 9),
            command=self.filter_this_year,
            padx=8,
            pady=4,
        )
        btn_this_year.pack(side="left", padx=3)
        self.style_button(btn_this_year, "#374151", "#4b5563")

        btn_this_month = tk.Button(
            quick_frame,
            text="This Month",
            font=("Segoe UI", 9),
            command=self.filter_this_month,
            padx=8,
            pady=4,
        )
        btn_this_month.pack(side="left", padx=3)
        self.style_button(btn_this_month, "#374151", "#4b5563")

        # Add Transaction Card
        tx_card = tk.Frame(left_frame, bg="#020617", bd=0, relief="flat")
        tx_card.pack(fill="x")

        title = tk.Label(
            tx_card,
            text="Add Transaction",
            font=("Segoe UI", 11, "bold"),
            bg="#020617",
            fg="#e5e7eb",
        )
        title.pack(anchor="w", padx=15, pady=(12, 8))

        # Type
        type_frame = tk.Frame(tx_card, bg="#020617")
        type_frame.pack(fill="x", padx=15, pady=(0, 5))
        tk.Label(
            type_frame,
            text="Type:",
            bg="#020617",
            fg="#e5e7eb",
            font=("Segoe UI", 9),
        ).pack(side="left")
        self.var_type = tk.StringVar(value="Income")
        ttk.Radiobutton(
            type_frame, text="Income", variable=self.var_type, value="Income"
        ).pack(side="left", padx=5)
        ttk.Radiobutton(
            type_frame, text="Expense", variable=self.var_type, value="Expense"
        ).pack(side="left", padx=5)

        # Amount
        tk.Label(
            tx_card,
            text="Amount (₹)",
            bg="#020617",
            fg="#e5e7eb",
            font=("Segoe UI", 9),
        ).pack(anchor="w", padx=15)
        self.entry_amount = tk.Entry(
            tx_card,
            bd=0,
            relief="flat",
            bg="#020617",
            fg="#f9fafb",
            insertbackground="#f9fafb",
        )
        self.entry_amount.pack(fill="x", padx=15, pady=(0, 4))
        tk.Frame(tx_card, height=1, bg="#1f2937").pack(fill="x", padx=15, pady=(0, 4))

        # Category
        tk.Label(
            tx_card,
            text="Category",
            bg="#020617",
            fg="#e5e7eb",
            font=("Segoe UI", 9),
        ).pack(anchor="w", padx=15)
        self.cmb_category = ttk.Combobox(tx_card, values=CATEGORIES, state="readonly")
        self.cmb_category.current(0)
        self.cmb_category.pack(fill="x", padx=15, pady=(0, 6))

        # Description
        tk.Label(
            tx_card,
            text="Description",
            bg="#020617",
            fg="#e5e7eb",
            font=("Segoe UI", 9),
        ).pack(anchor="w", padx=15)
        self.entry_desc = tk.Entry(
            tx_card,
            bd=0,
            relief="flat",
            bg="#020617",
            fg="#f9fafb",
            insertbackground="#f9fafb",
        )
        self.entry_desc.pack(fill="x", padx=15, pady=(0, 4))
        tk.Frame(tx_card, height=1, bg="#1f2937").pack(fill="x", padx=15, pady=(0, 4))

        # Date
        tk.Label(
            tx_card,
            text="Date (YYYY-MM-DD, optional)",
            bg="#020617",
            fg="#e5e7eb",
            font=("Segoe UI", 9),
        ).pack(anchor="w", padx=15)
        self.entry_date = tk.Entry(
            tx_card,
            bd=0,
            relief="flat",
            bg="#020617",
            fg="#f9fafb",
            insertbackground="#f9fafb",
        )
        self.entry_date.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.entry_date.pack(fill="x", padx=15, pady=(0, 4))
        tk.Frame(tx_card, height=1, bg="#1f2937").pack(fill="x", padx=15, pady=(0, 8))

        add_btn = tk.Button(
            tx_card,
            text="Add Transaction",
            font=("Segoe UI", 10, "bold"),
            command=self.add_transaction,
            padx=10,
            pady=6,
        )
        add_btn.pack(padx=15, pady=(5, 12), fill="x")
        self.style_button(add_btn, "#22c55e", "#16a34a")

        # -------- Right side: table --------
        right_frame = tk.Frame(content, bg="#0f172a")
        right_frame.pack(side="right", fill="both", expand=True, padx=20, pady=20)

        table_card = tk.Frame(right_frame, bg="#020617", bd=0, relief="flat")
        table_card.pack(fill="both", expand=True)

        title2 = tk.Label(
            table_card,
            text="Transaction History",
            font=("Segoe UI", 11, "bold"),
            bg="#020617",
            fg="#e5e7eb",
        )
        title2.pack(anchor="w", padx=15, pady=(12, 4))

        # Filter bar
        filter_frame = tk.Frame(table_card, bg="#020617")
        filter_frame.pack(fill="x", padx=15, pady=(0, 8))

        tk.Label(
            filter_frame,
            text="Year:",
            bg="#020617",
            fg="#e5e7eb",
            font=("Segoe UI", 9),
        ).pack(side="left")
        self.cmb_year = ttk.Combobox(filter_frame, state="readonly", width=8)
        self.cmb_year.pack(side="left", padx=5)

        tk.Label(
            filter_frame,
            text="Month:",
            bg="#020617",
            fg="#e5e7eb",
            font=("Segoe UI", 9),
        ).pack(side="left", padx=(10, 0))
        self.cmb_month = ttk.Combobox(
            filter_frame,
            state="readonly",
            width=8,
            values=list(self.month_name_to_num.keys()),
        )
        self.cmb_month.current(0)
        self.cmb_month.pack(side="left", padx=5)

        self.cmb_year.bind("<<ComboboxSelected>>", self.apply_filter)
        self.cmb_month.bind("<<ComboboxSelected>>", self.apply_filter)

        export_btn = tk.Button(
            filter_frame,
            text="Export Report",
            font=("Segoe UI", 9, "bold"),
            command=self.export_report,
            padx=10,
            pady=4,
        )
        export_btn.pack(side="right")
        self.style_button(export_btn, "#3b82f6", "#2563eb")

        columns = ("date", "type", "category", "amount", "description")
        self.tree = ttk.Treeview(
            table_card, columns=columns, show="headings", height=15
        )

        self.tree.heading("date", text="Date")
        self.tree.heading("type", text="Type")
        self.tree.heading("category", text="Category")
        self.tree.heading("amount", text="Amount (₹)")
        self.tree.heading("description", text="Description")

        self.tree.column("date", width=90, anchor="center")
        self.tree.column("type", width=80, anchor="center")
        self.tree.column("category", width=120, anchor="w")
        self.tree.column("amount", width=100, anchor="e")
        self.tree.column("description", width=260, anchor="w")

        style = ttk.Style()
        style.theme_use("default")
        style.configure(
            "Treeview",
            background="#020617",
            fieldbackground="#020617",
            foreground="#e5e7eb",
            rowheight=22,
        )
        style.configure("Treeview.Heading", background="#020617", foreground="#e5e7eb")
        style.map("Treeview", background=[("selected", "#1d4ed8")])

        self.tree.pack(fill="both", expand=True, padx=15, pady=(0, 15))

        self.populate_filter_values()
        self.refresh_dashboard()

    # ====== Quick Filters ======
    def filter_all(self):
        self.filter_year = None
        self.filter_month = None
        self.populate_filter_values()
        self.refresh_dashboard()

    def filter_this_year(self):
        year = datetime.now().year
        self.filter_year = year
        self.filter_month = None
        if not self.cmb_year["values"]:
            self.populate_filter_values()
        vals = list(self.cmb_year["values"])
        if str(year) in vals:
            self.cmb_year.set(str(year))
        else:
            self.cmb_year.set("All")
        self.cmb_month.set("All")
        self.refresh_dashboard()

    def filter_this_month(self):
        now = datetime.now()
        self.filter_year = now.year
        self.filter_month = now.month
        if not self.cmb_year["values"]:
            self.populate_filter_values()
        vals = list(self.cmb_year["values"])
        if str(now.year) in vals:
            self.cmb_year.set(str(now.year))
        else:
            self.cmb_year.set("All")
        month_name = [k for k, v in self.month_name_to_num.items() if v == now.month]
        if month_name:
            self.cmb_month.set(month_name[0])
        self.refresh_dashboard()

    # ====== Auth Handlers ======
    def login(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()

        if not username or not password:
            messagebox.showwarning("Warning", "Please enter username and password")
            return

        if self.fm.authenticate_user(username, password):
            self.current_user = username
            self.show_dashboard()
        else:
            messagebox.showerror("Error", "Invalid username or password")

    def register(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        full_name = self.entry_fullname.get().strip()
        email = self.entry_email.get().strip()
        phone = self.entry_phone.get().strip()

        if not username or not password or not full_name or not email or not phone:
            messagebox.showwarning(
                "Warning",
                "Please fill Username, Password, Full Name, Email and Phone for registration",
            )
            return

        ok = self.fm.register_user(username, password, full_name, email, phone)
        if ok:
            messagebox.showinfo("Success", "User registered. You can now login.")
        else:
            messagebox.showerror("Error", "Username already exists.")

    def logout(self):
        self.current_user = None
        self.show_login_screen()

    # ====== Filters ======
    def populate_filter_values(self):
        if not self.current_user:
            return

        txs = self.fm.get_user_transactions(self.current_user)

        years = sorted({int(t.date[:4]) for t in txs}) if txs else []
        values = ["All"] + [str(y) for y in years]
        self.cmb_year["values"] = values
        if values:
            self.cmb_year.set("All")

        self.filter_year = None
        self.filter_month = None
        self.cmb_month.set("All")

    def apply_filter(self, event=None):
        year_str = self.cmb_year.get()
        month_name = self.cmb_month.get()

        self.filter_year = int(year_str) if year_str and year_str != "All" else None
        self.filter_month = self.month_name_to_num.get(month_name, None)

        self.refresh_dashboard()

    # ====== Finance Handlers ======
    def add_transaction(self):
        if not self.current_user:
            messagebox.showerror("Error", "No user logged in")
            return

        amount_str = self.entry_amount.get().strip()
        category = self.cmb_category.get().strip()
        t_type = self.var_type.get()
        description = self.entry_desc.get().strip()
        date_str = self.entry_date.get().strip()

        if not amount_str:
            messagebox.showwarning("Warning", "Please enter amount")
            return

        try:
            amount = float(amount_str)
        except ValueError:
            messagebox.showerror("Error", "Invalid amount")
            return

        if date_str:
            try:
                datetime.strptime(date_str, "%Y-%m-%d")
            except ValueError:
                messagebox.showerror("Error", "Date must be YYYY-MM-DD")
                return
        else:
            date_str = None

        self.fm.add_transaction(
            username=self.current_user,
            amount=amount,
            category=category,
            t_type=t_type,
            description=description,
            date=date_str,
        )

        self.entry_amount.delete(0, tk.END)
        self.entry_desc.delete(0, tk.END)

        self.populate_filter_values()
        self.refresh_dashboard()

    def refresh_dashboard(self):
        if not self.current_user:
            return

        summary = self.fm.get_summary(
            self.current_user, self.filter_year, self.filter_month
        )
        self.lbl_income.config(text=f"Total Income: ₹{summary['total_income']:.2f}")
        self.lbl_expense.config(text=f"Total Expense: ₹{summary['total_expense']:.2f}")
        self.lbl_balance.config(text=f"Balance: ₹{summary['balance']:.2f}")

        breakdown_lines = []
        cb = summary["category_breakdown"]
        total_expense = summary["total_expense"] if summary["total_expense"] else 1
        for cat, amt in cb.items():
            perc = (amt / total_expense) * 100
            breakdown_lines.append(f"{cat}: ₹{amt:.2f} ({perc:.1f}%)")
        self.lbl_breakdown.config(text="\n".join(breakdown_lines))

        for row in self.tree.get_children():
            self.tree.delete(row)

        txs = self.fm.get_user_transactions(
            self.current_user, self.filter_year, self.filter_month
        )
        for t in txs:
            self.tree.insert(
                "",
                tk.END,
                values=(t.date, t.t_type, t.category, f"{t.amount:.2f}", t.description),
            )

    def export_report(self):
        if not self.current_user:
            messagebox.showerror("Error", "No user logged in")
            return

        path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=(("Text files", "*.txt"), ("All files", "*.*")),
            title="Save Finance Report",
        )
        if not path:
            return

        try:
            self.fm.export_report(
                self.current_user, path, self.filter_year, self.filter_month
            )
            messagebox.showinfo("Success", "Report exported successfully.")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to export report:\n{e}")
