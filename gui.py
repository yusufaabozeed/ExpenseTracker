import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

from Yusuf.load_data_from_file import load_data_from_file
from Yusuf.save_data_and_print import save_data_and_print

from Mohannad.add_expense import add_expense
from Mohannad.add_income import add_income
from Mohannad.update_transaction import update_transaction
from Mohannad.delete_transaction import delete_transaction
from Mohannad.search_by_category import search_by_category

from Abdelrahman.calculate_total_income import calculate_total_income
from Abdelrahman.calculate_total_expenses import calculate_total_expenses
from Abdelrahman.calculate_remaining_budget import calculate_remaining_budget
from Abdelrahman.calculate_category_totals import calculate_category_totals
from Abdelrahman.compare_category_expenses import compare_category_expenses


class SmartExpenseTrackerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Code Of War - Smart Expense Tracker")
        self.root.geometry("1050x660")
        self.root.configure(bg="#F0F4F8")
        self.root.minsize(960, 600)

        self.filename = "transactions.csv"
        self.transactions = load_data_from_file(self.filename)

        self._setup_styles()
        self._build_header()
        self._build_summary_cards()
        self._build_main_content()
        self.refresh_ui()

    def _setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", background="#FFFFFF", foreground="#1E293B", rowheight=28, fieldbackground="#FFFFFF", font=("Segoe UI", 10))
        style.configure("Treeview.Heading", background="#1E3A8A", foreground="#FFFFFF", font=("Segoe UI", 10, "bold"))
        style.map("Treeview", background=[("selected", "#DBEAFE")], foreground=[("selected", "#1E3A8A")])
        style.configure("TNotebook", background="#F0F4F8", borderwidth=0)
        style.configure("TNotebook.Tab", font=("Segoe UI", 10, "bold"), padding=[12, 6])

    def _build_header(self):
        header = tk.Frame(self.root, bg="#1E3A8A", height=60)
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="Code Of War  |  Smart Expense Tracker",
            bg="#1E3A8A",
            fg="#FFFFFF",
            font=("Segoe UI", 16, "bold"),
        ).pack(side="left", padx=20)

        tk.Label(
            header,
            text="CSAI 101 Team Project",
            bg="#1E3A8A",
            fg="#93C5FD",
            font=("Segoe UI", 10),
        ).pack(side="right", padx=20)

    def _build_summary_cards(self):
        cards_frame = tk.Frame(self.root, bg="#F0F4F8")
        cards_frame.pack(fill="x", padx=20, pady=15)

        self.income_var = tk.StringVar(value="0.00")
        self.expense_var = tk.StringVar(value="0.00")
        self.balance_var = tk.StringVar(value="0.00")

        self._create_card(cards_frame, "Total Income", self.income_var, "#16A34A", 0)
        self._create_card(cards_frame, "Total Expenses", self.expense_var, "#DC2626", 1)
        self._create_card(cards_frame, "Remaining Budget", self.balance_var, "#2563EB", 2)

        for col in range(3):
            cards_frame.columnconfigure(col, weight=1)

    def _create_card(self, parent, title, text_var, accent_color, col):
        card = tk.Frame(parent, bg="#FFFFFF", bd=1, relief="solid", highlightbackground="#CBD5E1", highlightthickness=1)
        card.grid(row=0, column=col, sticky="ew", padx=6)

        bar = tk.Frame(card, bg=accent_color, height=4)
        bar.pack(fill="x")

        tk.Label(card, text=title, bg="#FFFFFF", fg="#64748B", font=("Segoe UI", 10, "bold")).pack(anchor="w", padx=15, pady=(10, 2))
        tk.Label(card, textvariable=text_var, bg="#FFFFFF", fg=accent_color, font=("Segoe UI", 18, "bold")).pack(anchor="w", padx=15, pady=(0, 12))

    def _build_main_content(self):
        main_frame = tk.Frame(self.root, bg="#F0F4F8")
        main_frame.pack(fill="both", expand=True, padx=20, pady=(0, 15))

        # Left Panel: Forms (Mohannad's Module)
        left_panel = tk.Frame(main_frame, bg="#FFFFFF", width=340, highlightbackground="#CBD5E1", highlightthickness=1)
        left_panel.pack(side="left", fill="y", padx=(0, 12))
        left_panel.pack_propagate(False)

        notebook = ttk.Notebook(left_panel)
        notebook.pack(fill="both", expand=True, padx=10, pady=10)

        self._build_add_expense_tab(notebook)
        self._build_add_income_tab(notebook)
        self._build_update_delete_tab(notebook)

        # Right Panel: Table, Search & Analytics (Yusuf & Abdelrahman's Modules)
        right_panel = tk.Frame(main_frame, bg="#FFFFFF", highlightbackground="#CBD5E1", highlightthickness=1)
        right_panel.pack(side="right", fill="both", expand=True)

        # Search Bar
        search_bar = tk.Frame(right_panel, bg="#FFFFFF")
        search_bar.pack(fill="x", padx=15, pady=12)

        tk.Label(search_bar, text="Filter Expenses by Category:", bg="#FFFFFF", fg="#334155", font=("Segoe UI", 10, "bold")).pack(side="left")

        self.search_cat_var = tk.StringVar(value="All")
        search_combo = ttk.Combobox(
            search_bar,
            textvariable=self.search_cat_var,
            values=["All", "Food", "Transport", "Shopping", "Other"],
            state="readonly",
            width=14,
        )
        search_combo.pack(side="left", padx=8)

        tk.Button(
            search_bar, text="Search", command=self.handle_search, bg="#2563EB", fg="#FFFFFF",
            font=("Segoe UI", 9, "bold"), relief="flat", padx=12, pady=3, cursor="hand2"
        ).pack(side="left", padx=4)

        tk.Button(
            search_bar, text="Show All", command=self.refresh_ui, bg="#64748B", fg="#FFFFFF",
            font=("Segoe UI", 9, "bold"), relief="flat", padx=10, pady=3, cursor="hand2"
        ).pack(side="left", padx=4)

        # Transactions Table
        table_frame = tk.Frame(right_panel, bg="#FFFFFF")
        table_frame.pack(fill="both", expand=True, padx=15)

        columns = ("id", "type", "amount", "category", "date")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings")
        self.tree.heading("id", text="ID")
        self.tree.heading("type", text="Type")
        self.tree.heading("amount", text="Amount")
        self.tree.heading("category", text="Category / Source")
        self.tree.heading("date", text="Date")

        self.tree.column("id", width=55, anchor="center")
        self.tree.column("type", width=95, anchor="center")
        self.tree.column("amount", width=110, anchor="e")
        self.tree.column("category", width=160, anchor="center")
        self.tree.column("date", width=115, anchor="center")

        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        self.tree.bind("<<TreeviewSelect>>", self.on_row_select)

        # Bottom Action Buttons
        actions_bar = tk.Frame(right_panel, bg="#FFFFFF")
        actions_bar.pack(fill="x", padx=15, pady=12)

        tk.Button(
            actions_bar, text="Analytics Report", command=self.show_analytics_popup,
            bg="#0F766E", fg="#FFFFFF", font=("Segoe UI", 10, "bold"), relief="flat", padx=14, pady=6, cursor="hand2"
        ).pack(side="left", padx=(0, 8))

        tk.Button(
            actions_bar, text="Save to File", command=self.handle_save,
            bg="#1D4ED8", fg="#FFFFFF", font=("Segoe UI", 10, "bold"), relief="flat", padx=14, pady=6, cursor="hand2"
        ).pack(side="left", padx=8)

        tk.Button(
            actions_bar, text="Reset System Data", command=self.handle_reset,
            bg="#DC2626", fg="#FFFFFF", font=("Segoe UI", 10, "bold"), relief="flat", padx=14, pady=6, cursor="hand2"
        ).pack(side="right")

    def _build_add_expense_tab(self, notebook):
        tab = tk.Frame(notebook, bg="#FFFFFF", padx=12, pady=12)
        notebook.add(tab, text="Add Expense")

        tk.Label(tab, text="Amount:", bg="#FFFFFF", font=("Segoe UI", 10, "bold")).pack(anchor="w", pady=(4, 2))
        self.exp_amount_entry = ttk.Entry(tab, font=("Segoe UI", 10))
        self.exp_amount_entry.pack(fill="x", pady=(0, 10))

        tk.Label(tab, text="Category:", bg="#FFFFFF", font=("Segoe UI", 10, "bold")).pack(anchor="w", pady=(4, 2))
        self.exp_cat_var = tk.StringVar(value="Food")
        ttk.Combobox(
            tab, textvariable=self.exp_cat_var,
            values=["Food", "Transport", "Shopping", "Other"], state="readonly", font=("Segoe UI", 10)
        ).pack(fill="x", pady=(0, 10))

        tk.Label(tab, text="Date (YYYY-MM-DD):", bg="#FFFFFF", font=("Segoe UI", 10, "bold")).pack(anchor="w", pady=(4, 2))
        self.exp_date_entry = ttk.Entry(tab, font=("Segoe UI", 10))
        self.exp_date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.exp_date_entry.pack(fill="x", pady=(0, 16))

        tk.Button(
            tab, text="+ Add Expense", command=self.handle_add_expense,
            bg="#DC2626", fg="#FFFFFF", font=("Segoe UI", 10, "bold"), relief="flat", pady=8, cursor="hand2"
        ).pack(fill="x")

    def _build_add_income_tab(self, notebook):
        tab = tk.Frame(notebook, bg="#FFFFFF", padx=12, pady=12)
        notebook.add(tab, text="Add Income")

        tk.Label(tab, text="Amount:", bg="#FFFFFF", font=("Segoe UI", 10, "bold")).pack(anchor="w", pady=(4, 2))
        self.inc_amount_entry = ttk.Entry(tab, font=("Segoe UI", 10))
        self.inc_amount_entry.pack(fill="x", pady=(0, 10))

        tk.Label(tab, text="Income Source (e.g. Salary, Bonus):", bg="#FFFFFF", font=("Segoe UI", 10, "bold")).pack(anchor="w", pady=(4, 2))
        self.inc_source_entry = ttk.Entry(tab, font=("Segoe UI", 10))
        self.inc_source_entry.pack(fill="x", pady=(0, 10))

        tk.Label(tab, text="Date (YYYY-MM-DD):", bg="#FFFFFF", font=("Segoe UI", 10, "bold")).pack(anchor="w", pady=(4, 2))
        self.inc_date_entry = ttk.Entry(tab, font=("Segoe UI", 10))
        self.inc_date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.inc_date_entry.pack(fill="x", pady=(0, 16))

        tk.Button(
            tab, text="+ Add Income", command=self.handle_add_income,
            bg="#16A34A", fg="#FFFFFF", font=("Segoe UI", 10, "bold"), relief="flat", pady=8, cursor="hand2"
        ).pack(fill="x")

    def _build_update_delete_tab(self, notebook):
        tab = tk.Frame(notebook, bg="#FFFFFF", padx=12, pady=12)
        notebook.add(tab, text="Edit / Delete")

        tk.Label(tab, text="Transaction ID (or click a row):", bg="#FFFFFF", font=("Segoe UI", 10, "bold")).pack(anchor="w", pady=(2, 2))
        self.edit_id_entry = ttk.Entry(tab, font=("Segoe UI", 10))
        self.edit_id_entry.pack(fill="x", pady=(0, 8))

        tk.Label(tab, text="New Amount (optional):", bg="#FFFFFF", font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=(2, 2))
        self.edit_amount_entry = ttk.Entry(tab, font=("Segoe UI", 10))
        self.edit_amount_entry.pack(fill="x", pady=(0, 8))

        tk.Label(tab, text="New Category (Expenses only, optional):", bg="#FFFFFF", font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=(2, 2))
        self.edit_cat_var = tk.StringVar(value="")
        ttk.Combobox(
            tab, textvariable=self.edit_cat_var,
            values=["", "Food", "Transport", "Shopping", "Other"], state="readonly", font=("Segoe UI", 10)
        ).pack(fill="x", pady=(0, 8))

        tk.Label(tab, text="New Date YYYY-MM-DD (optional):", bg="#FFFFFF", font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=(2, 2))
        self.edit_date_entry = ttk.Entry(tab, font=("Segoe UI", 10))
        self.edit_date_entry.pack(fill="x", pady=(0, 12))

        tk.Button(
            tab, text="Update Transaction", command=self.handle_update,
            bg="#2563EB", fg="#FFFFFF", font=("Segoe UI", 10, "bold"), relief="flat", pady=7, cursor="hand2"
        ).pack(fill="x", pady=(0, 8))

        tk.Button(
            tab, text="Delete Transaction", command=self.handle_delete,
            bg="#DC2626", fg="#FFFFFF", font=("Segoe UI", 10, "bold"), relief="flat", pady=7, cursor="hand2"
        ).pack(fill="x")

    def _validate_date(self, date_str):
        try:
            datetime.strptime(date_str, "%Y-%m-%d")
            return True
        except ValueError:
            return False

    def _next_id(self):
        return max([t["id"] for t in self.transactions], default=0) + 1

    def on_row_select(self, _event):
        selected = self.tree.selection()
        if selected:
            values = self.tree.item(selected[0], "values")
            self.edit_id_entry.delete(0, tk.END)
            self.edit_id_entry.insert(0, values[0])

    def handle_add_expense(self):
        try:
            amount = float(self.exp_amount_entry.get().strip())
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid numeric amount.")
            return

        category = self.exp_cat_var.get().strip()
        date = self.exp_date_entry.get().strip()
        if not self._validate_date(date):
            messagebox.showerror("Invalid Date", "Date must be in YYYY-MM-DD format.")
            return

        if add_expense(self.transactions, amount, category, date, self._next_id()):
            self.exp_amount_entry.delete(0, tk.END)
            save_data_and_print(self.transactions, self.filename)
            self.refresh_ui()
            messagebox.showinfo("Success", "Expense added and saved!")
        else:
            messagebox.showerror("Error", "Could not add expense. Check amount and category.")

    def handle_add_income(self):
        try:
            amount = float(self.inc_amount_entry.get().strip())
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid numeric amount.")
            return

        source = self.inc_source_entry.get().strip()
        if not source:
            messagebox.showerror("Invalid Input", "Income source cannot be empty.")
            return

        date = self.inc_date_entry.get().strip()
        if not self._validate_date(date):
            messagebox.showerror("Invalid Date", "Date must be in YYYY-MM-DD format.")
            return

        if add_income(self.transactions, amount, source, date, self._next_id()):
            self.inc_amount_entry.delete(0, tk.END)
            self.inc_source_entry.delete(0, tk.END)
            save_data_and_print(self.transactions, self.filename)
            self.refresh_ui()
            messagebox.showinfo("Success", "Income added and saved!")
        else:
            messagebox.showerror("Error", "Could not add income. Amount must be greater than 0.")

    def handle_update(self):
        try:
            tx_id = int(self.edit_id_entry.get().strip())
        except ValueError:
            messagebox.showerror("Invalid ID", "Please enter a valid numeric Transaction ID.")
            return

        raw_amount = self.edit_amount_entry.get().strip()
        new_amount = None
        if raw_amount:
            try:
                new_amount = float(raw_amount)
            except ValueError:
                messagebox.showerror("Invalid Amount", "New amount must be a valid number.")
                return

        raw_cat = self.edit_cat_var.get().strip()
        new_cat = raw_cat if raw_cat else None

        raw_date = self.edit_date_entry.get().strip()
        new_date = None
        if raw_date:
            if not self._validate_date(raw_date):
                messagebox.showerror("Invalid Date", "New date must be in YYYY-MM-DD format.")
                return
            new_date = raw_date

        if update_transaction(self.transactions, tx_id, new_amount, new_cat, new_date):
            self.edit_amount_entry.delete(0, tk.END)
            self.edit_cat_var.set("")
            self.edit_date_entry.delete(0, tk.END)
            save_data_and_print(self.transactions, self.filename)
            self.refresh_ui()
            messagebox.showinfo("Updated", f"Transaction #{tx_id} updated successfully!")
        else:
            messagebox.showerror("Update Failed", "Check Transaction ID, amount, or category rules.")

    def handle_delete(self):
        try:
            tx_id = int(self.edit_id_entry.get().strip())
        except ValueError:
            messagebox.showerror("Invalid ID", "Please enter a valid numeric Transaction ID.")
            return

        if delete_transaction(self.transactions, tx_id):
            self.edit_id_entry.delete(0, tk.END)
            save_data_and_print(self.transactions, self.filename)
            self.refresh_ui()
            messagebox.showinfo("Deleted", f"Transaction #{tx_id} deleted!")
        else:
            messagebox.showerror("Not Found", f"No transaction found with ID #{tx_id}.")

    def handle_search(self):
        selected_cat = self.search_cat_var.get()
        if selected_cat == "All":
            self.refresh_ui()
            return
        results = search_by_category(self.transactions, selected_cat)
        self._populate_table(results)

    def handle_save(self):
        save_data_and_print(self.transactions, self.filename)
        messagebox.showinfo("Saved", f"All records saved to '{self.filename}'.")

    def handle_reset(self):
        confirm = messagebox.askyesno(
            "Confirm System Reset",
            "WARNING: This will permanently delete all transactions from memory and file.\n\nAre you sure?"
        )
        if confirm:
            self.transactions.clear()
            with open(self.filename, "w", encoding="utf-8") as file:
                file.write("")
            self.refresh_ui()
            messagebox.showinfo("Reset Complete", "All system data has been cleared.")

    def show_analytics_popup(self):
        win = tk.Toplevel(self.root)
        win.title("Financial Analytics Report")
        win.geometry("440x420")
        win.configure(bg="#FFFFFF")

        tk.Label(win, text="Financial Analytics Summary", bg="#1E3A8A", fg="#FFFFFF", font=("Segoe UI", 13, "bold"), pady=10).pack(fill="x")

        income = calculate_total_income(self.transactions)
        expenses = calculate_total_expenses(self.transactions)
        remaining = calculate_remaining_budget(self.transactions)
        cat_totals = calculate_category_totals(self.transactions)
        comparison = compare_category_expenses(self.transactions)

        lines = [
            f"Total Income:       {income:.2f}",
            f"Total Expenses:     {expenses:.2f}",
            f"Remaining Budget:   {remaining:.2f}",
            "",
            "--- Expenses by Category ---",
        ]
        if not cat_totals:
            lines.append("No expenses recorded yet.")
        else:
            for cat, val in cat_totals.items():
                lines.append(f"  • {cat:<14}: {val:.2f}")

        lines.append("")
        lines.append("--- Category Comparison ---")
        lines.append(comparison)

        text_box = tk.Text(win, font=("Consolas", 10), bg="#F8FAFC", fg="#1E293B", relief="flat", padx=15, pady=15)
        text_box.pack(fill="both", expand=True, padx=15, pady=15)
        text_box.insert("1.0", "\n".join(lines))
        text_box.config(state="disabled")

    def _populate_table(self, data_list):
        for row in self.tree.get_children():
            self.tree.delete(row)
        for item in data_list:
            self.tree.insert(
                "",
                "end",
                values=(
                    item["id"],
                    item["type"].capitalize(),
                    f"{item['amount']:.2f}",
                    item["category"],
                    item["date"],
                ),
            )

    def refresh_ui(self):
        self.search_cat_var.set("All")
        self._populate_table(self.transactions)
        self.income_var.set(f"{calculate_total_income(self.transactions):.2f}")
        self.expense_var.set(f"{calculate_total_expenses(self.transactions):.2f}")
        self.balance_var.set(f"{calculate_remaining_budget(self.transactions):.2f}")


def launch_gui():
    root = tk.Tk()
    SmartExpenseTrackerGUI(root)
    root.mainloop()


if __name__ == "__main__":
    launch_gui()
