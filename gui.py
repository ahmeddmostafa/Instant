import tkinter as tk
from tkinter import ttk, messagebox


#  COLOURS

BG = "#0F1117"
CARD = "#1A1D27"
ACCENT = "#4F8EF7"
SUCCESS = "#2ECC71"
DANGER = "#E74C3C"
TEXT = "#EAEAEA"
SUBTEXT = "#7A7F9A"
BORDER = "#2A2D3E"
 
FONT_H1 = ("Segoe UI", 22, "bold")
FONT_H2 = ("Segoe UI", 14, "bold")
FONT_BODY = ("Segoe UI", 11)
FONT_SMALL = ("Segoe UI", 9)
 
 
def primary_btn(parent, text, command, color=ACCENT):
    return tk.Button(
        parent, text=text, command=command,
        bg=color, fg="white", font=("Segoe UI", 11, "bold"),
        relief="flat", cursor="hand2", padx=20, pady=8,
        activebackground=color, activeforeground="white"
    )


#  APP CONTROLLER  — single root window
class App:
    def __init__(self, db):
        self.db   = db
        self.root = tk.Tk()
        self.root.configure(bg=BG)
        self.root.resizable(True, True)
        self._show_login()
        self.root.mainloop()
 
    # ── clear all widgets ──
    def _clear(self):
        for w in self.root.winfo_children():
            w.destroy()
 
    def _show_login(self):
        self._clear()
        self.root.title("Digital Wallet — Login")
        self.root.geometry("420x560")
        self.root.minsize(380, 520)
        LoginScreen(self.root, self.db, self._on_login_success, self._show_register)
 
    def _on_login_success(self, user):
        self._clear()
        self.root.title(f"Digital Wallet — {user.username}")
        self.root.geometry("640x600")
        self.root.minsize(580, 520)
        DashboardScreen(self.root, user, self.db, self._show_login)
 
    def _show_register(self):
        self._clear()
        self.root.title("Digital Wallet — Register")
        self.root.geometry("420x580")
        self.root.minsize(380, 540)
        RegisterScreen(self.root, self.db, self._show_login, self._on_login_success)
 
    def _show_dashboard(self, user):
        self._on_login_success(user)

#  LOGIN SCREEN
class LoginScreen:
    def __init__(self, root, db, on_success, on_register=None):
        self.root        = root
        self.db          = db
        self.on_success  = on_success    # callback(user)
        self.on_register = on_register   # callback() → go to register screen
        self._build()
 
    def _build(self):
        tk.Label(self.root, text="💳", font=("Segoe UI", 48),
                 bg=BG, fg=ACCENT).pack(pady=(50, 5))
        tk.Label(self.root, text="Digital Wallet",
                 font=FONT_H1, bg=BG, fg=TEXT).pack()
        tk.Label(self.root, text="Secure. Simple. Fast.",
                 font=FONT_SMALL, bg=BG, fg=SUBTEXT).pack(pady=(2, 30))
 
        card = tk.Frame(self.root, bg=CARD, padx=30, pady=30)
        card.pack(padx=40, fill="x")
 
        # Username
        tk.Label(card, text="Username", font=FONT_SMALL,
                 bg=CARD, fg=SUBTEXT).pack(anchor="w")
        self.entry_user = tk.Entry(card, font=FONT_BODY, bg=BORDER,
                                   fg=TEXT, insertbackground=TEXT, relief="flat")
        self.entry_user.pack(fill="x", ipady=8, pady=(2, 14))
 
        # PIN
        tk.Label(card, text="PIN", font=FONT_SMALL,
                 bg=CARD, fg=SUBTEXT).pack(anchor="w")
        self.entry_pin = tk.Entry(card, show="●", font=FONT_BODY,
                                  bg=BORDER, fg=TEXT,
                                  insertbackground=TEXT, relief="flat")
        self.entry_pin.pack(fill="x", ipady=8, pady=(2, 20))
 
        primary_btn(card, "Login",    self._login).pack(fill="x", pady=(0, 10))
 
        # Divider
        tk.Label(card, text="─────── or ───────", font=FONT_SMALL,
                 bg=CARD, fg=SUBTEXT).pack(pady=(4, 8))
 
        primary_btn(card, "Don't have an account? Register", self._register, color="#2E3250").pack(fill="x")
 
    def _login(self):
        username = self.entry_user.get().strip()
        pin      = self.entry_pin.get().strip()
        if not username or not pin:
            messagebox.showwarning("Missing Info", "Please enter username and PIN.")
            return
        user = self.db.login(username, pin)
        if user:
            self.on_success(user)
        else:
            messagebox.showerror("Login Failed", "Invalid username or PIN.")
 
    def _register(self):
        self.on_register()

# Register
class RegisterScreen:
    def __init__(self, root, db, on_back, on_success):
        self.root       = root
        self.db         = db
        self.on_back    = on_back      # go back to login
        self.on_success = on_success   # auto-login after register
        self._build()
 
    def _build(self):
        # Header
        tk.Label(self.root, text="💳", font=("Segoe UI", 48),
                 bg=BG, fg=ACCENT).pack(pady=(40, 5))
        tk.Label(self.root, text="Create Account",
                 font=FONT_H1, bg=BG, fg=TEXT).pack()
        tk.Label(self.root, text="Join Digital Wallet today.",
                 font=FONT_SMALL, bg=BG, fg=SUBTEXT).pack(pady=(2, 24))
 
        # Form Card
        card = tk.Frame(self.root, bg=CARD, padx=30, pady=30)
        card.pack(padx=40, fill="x")
 
        # Username
        tk.Label(card, text="Username", font=FONT_SMALL,
                 bg=CARD, fg=SUBTEXT).pack(anchor="w")
        self.entry_user = tk.Entry(card, font=FONT_BODY, bg=BORDER,
                                   fg=TEXT, insertbackground=TEXT, relief="flat")
        self.entry_user.pack(fill="x", ipady=8, pady=(2, 14))
        self.entry_user.focus_set()
 
        # PIN
        tk.Label(card, text="PIN (min 4 digits)", font=FONT_SMALL,
                 bg=CARD, fg=SUBTEXT).pack(anchor="w")
        self.entry_pin = tk.Entry(card, show="●", font=FONT_BODY,
                                  bg=BORDER, fg=TEXT,
                                  insertbackground=TEXT, relief="flat")
        self.entry_pin.pack(fill="x", ipady=8, pady=(2, 14))
 
        # Confirm PIN
        tk.Label(card, text="Confirm PIN", font=FONT_SMALL,
                 bg=CARD, fg=SUBTEXT).pack(anchor="w")
        self.entry_confirm = tk.Entry(card, show="●", font=FONT_BODY,
                                      bg=BORDER, fg=TEXT,
                                      insertbackground=TEXT, relief="flat")
        self.entry_confirm.pack(fill="x", ipady=8, pady=(2, 20))
 
        # Register button
        primary_btn(card, "Create Account", self._register, SUCCESS).pack(fill="x", pady=(0, 8))
 
        # Back to Login link
        tk.Button(card, text="← Back to Login", command=self.on_back,
                  bg=CARD, fg=SUBTEXT, relief="flat",
                  font=FONT_SMALL, cursor="hand2",
                  activebackground=CARD, activeforeground=TEXT).pack()
 
    def _register(self):
        username = self.entry_user.get().strip()
        pin      = self.entry_pin.get().strip()
        confirm  = self.entry_confirm.get().strip()
 
        # Validation 
        if not username or not pin or not confirm:
            messagebox.showwarning("Missing Info",
                                   "Please fill in all fields.", parent=self.root)
            return
 
        if len(username) < 3:
            messagebox.showwarning("Invalid Username",
                                   "Username must be at least 3 characters.", parent=self.root)
            return
 
        if not pin.isdigit():
            messagebox.showwarning("Invalid PIN",
                                   "PIN must contain numbers only.", parent=self.root)
            return
 
        if len(pin) < 4:
            messagebox.showwarning("Weak PIN",
                                   "PIN must be at least 4 digits.", parent=self.root)
            return
 
        if pin != confirm:
            messagebox.showerror("PIN Mismatch",
                                 "PINs do not match. Please try again.", parent=self.root)
            self.entry_confirm.delete(0, tk.END)
            return
 
        # Register
        success = self.db.register(username, pin)
        if success:
            messagebox.showinfo("Account Created ",
                                f"Welcome, {username}!\nLogging you in...",
                                parent=self.root)
            # Auto-login after register
            user = self.db.login(username, pin)
            self.on_success(user)
        else:
            messagebox.showerror("Username Taken",
                                 f"'{username}' is already taken.\nPlease choose another.",
                                 parent=self.root)
            self.entry_user.delete(0, tk.END)
            self.entry_user.focus_set()

#  DASHBOARD SCREEN
class DashboardScreen:
    def __init__(self, root, user, db, on_logout):
        self.root      = root
        self.user      = user
        self.db        = db
        self.on_logout = on_logout   # callback to go back to login
        self._build()
        self._refresh()              # load balance + history immediately
 
    def _build(self):
        # Top Bar
        topbar = tk.Frame(self.root, bg=CARD, pady=16, padx=24)
        topbar.pack(fill="x")
 
        tk.Label(topbar, text=f"👤  {self.user.username}",
                 font=FONT_H2, bg=CARD, fg=TEXT).pack(side="left")
        tk.Button(topbar, text="Logout", command=self._logout,
                  bg=DANGER, fg="white", relief="flat",
                  font=FONT_SMALL, cursor="hand2", padx=10).pack(side="right")
 
        # Balance Card
        bal_frame = tk.Frame(self.root, bg=ACCENT, pady=24, padx=24)
        bal_frame.pack(fill="x", padx=20, pady=(16, 0))
 
        tk.Label(bal_frame, text="Current Balance",
                 font=FONT_SMALL, bg=ACCENT, fg="white").pack()
 
        # lbl_balance is what we update after every operation
        self.lbl_balance = tk.Label(
            bal_frame,
            text="$0.00",
            font=("Segoe UI", 32, "bold"),
            bg=ACCENT, fg="white"
        )
        self.lbl_balance.pack()
 
        # Action Buttons
        btn_frame = tk.Frame(self.root, bg=BG, pady=16)
        btn_frame.pack()
 
        primary_btn(btn_frame, "⬆  Deposit",
                    self._open_deposit,  SUCCESS).pack(side="left", padx=6)
        primary_btn(btn_frame, "⬇  Withdraw",
                    self._open_withdraw, DANGER).pack(side="left", padx=6)
        primary_btn(btn_frame, "↔  Transfer",
                    self._open_transfer, ACCENT).pack(side="left", padx=6)
 
        # Transaction History
        tk.Label(self.root, text="Transaction History",
                 font=FONT_H2, bg=BG, fg=TEXT).pack(anchor="w", padx=24)
 
        tree_frame = tk.Frame(self.root, bg=BG)
        tree_frame.pack(fill="both", expand=True, padx=20, pady=(6, 20))
 
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview",
                        background=CARD, foreground=TEXT,
                        fieldbackground=CARD, rowheight=30,
                        font=FONT_BODY)
        style.configure("Treeview.Heading",
                        background=BORDER, foreground=SUBTEXT,
                        font=("Segoe UI", 10, "bold"))
        style.map("Treeview", background=[("selected", ACCENT)])
 
        self.tree = ttk.Treeview(
            tree_frame,
            columns=("type", "amount", "details", "balance_after", "date"),
            show="headings"
        )
        self.tree.heading("type", text="Type")
        self.tree.heading("amount", text="Amount")
        self.tree.heading("details", text="Details")
        self.tree.heading("balance_after", text="Balance After")
        self.tree.heading("date", text="Date & Time")
 
        self.tree.column("type", width=80,  anchor="center")
        self.tree.column("amount", width=100, anchor="center")
        self.tree.column("details", width=220)
        self.tree.column("balance_after", width=110, anchor="center")
        self.tree.column("date", width=150, anchor="center")
 
        sb = ttk.Scrollbar(tree_frame, orient="vertical",
                           command=self.tree.yview)
        self.tree.configure(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y")
        self.tree.pack(fill="both", expand=True)
 
    # Refresh: called after every operation
    def _refresh(self):
        # Update balance label
        balance = self.user.wallet.get_balance()
        self.lbl_balance.config(text=f"${balance:,.2f}")
 
        # Rebuild transaction list
        for row in self.tree.get_children():
            self.tree.delete(row)
 
        transactions = self.user.wallet.get_transactions()
        for t in reversed(transactions):
            self.tree.insert("", "end", values=(
                t.get_type().capitalize(),
                f"${t.get_amount():,.2f}",
                t.get_details(),
                f"${t.get_balance_after():,.2f}",
                t.get_date()
            ))
 
    # Modal openers
    def _open_deposit(self):
        DepositModal(self.root, self.user, self._refresh)
 
    def _open_withdraw(self):
        WithdrawModal(self.root, self.user, self._refresh)
 
    def _open_transfer(self):
        TransferModal(self.root, self.user, self.db, self._refresh)
 
    def _logout(self):
        self.on_logout()


#  MODAL BASE
class _BaseModal(tk.Toplevel):
    def __init__(self, parent, title, width=360, height=260):
        super().__init__(parent)
        self.title(title)
        self.geometry(f"{width}x{height}")
        self.configure(bg=BG)
        self.resizable(False, False)
        self.grab_set()
        self.focus_set()
 
        tk.Label(self, text=title, font=FONT_H2,
                 bg=BG, fg=TEXT).pack(pady=(24, 16))
 
    def _amount_field(self):
        tk.Label(self, text="Amount ($)", font=FONT_SMALL,
                 bg=BG, fg=SUBTEXT).pack(anchor="w", padx=40)
        entry = tk.Entry(self, font=FONT_BODY, bg=BORDER,
                         fg=TEXT, insertbackground=TEXT, relief="flat")
        entry.pack(fill="x", padx=40, ipady=8, pady=(2, 16))
        entry.focus_set()
        return entry
 
    def _parse_amount(self, entry):
        try:
            val = float(entry.get().strip())
            if val <= 0:
                raise ValueError
            return val
        except ValueError:
            messagebox.showerror("Invalid Amount",
                                 "Please enter a valid positive number.", parent=self)
            return None


#  DEPOSIT MODAL
class DepositModal(_BaseModal):
    def __init__(self, parent, user, refresh_cb):
        super().__init__(parent, "⬆  Deposit Funds")
        self.user       = user
        self.refresh_cb = refresh_cb
        self.entry_amt  = self._amount_field()
        primary_btn(self, "Confirm Deposit",
                    self._confirm, SUCCESS).pack(padx=40, fill="x")
 
    def _confirm(self):
        amount = self._parse_amount(self.entry_amt)
        if amount is None:
            return
        success = self.user.wallet.deposit(amount)
        if success:
            self.refresh_cb()          # update balance + history NOW
            messagebox.showinfo("Success ",
                                f"${amount:,.2f} deposited.", parent=self)
            self.destroy()
        else:
            messagebox.showerror("Failed", "Deposit failed.", parent=self)


#  WITHDRAW MODAL
class WithdrawModal(_BaseModal):
    def __init__(self, parent, user, refresh_cb):
        super().__init__(parent, "⬇  Withdraw Funds")
        self.user       = user
        self.refresh_cb = refresh_cb
        self.entry_amt  = self._amount_field()
        primary_btn(self, "Confirm Withdrawal",
                    self._confirm, DANGER).pack(padx=40, fill="x")
 
    def _confirm(self):
        amount = self._parse_amount(self.entry_amt)
        if amount is None:
            return
        success = self.user.wallet.withdraw(amount)
        if success:
            self.refresh_cb()          # ← update balance + history NOW
            messagebox.showinfo("Success ",
                                f"${amount:,.2f} withdrawn.", parent=self)
            self.destroy()
        else:
            messagebox.showerror("Failed",
                                 "Insufficient balance or invalid amount.",
                                 parent=self)


#  TRANSFER MODAL
class TransferModal(_BaseModal):
    def __init__(self, parent, user, db, refresh_cb):
        super().__init__(parent, "↔  Transfer Funds", height=340)
        self.user       = user
        self.db         = db
        self.refresh_cb = refresh_cb
 
        tk.Label(self, text="Recipient Username", font=FONT_SMALL,
                 bg=BG, fg=SUBTEXT).pack(anchor="w", padx=40)
        self.entry_target = tk.Entry(self, font=FONT_BODY, bg=BORDER,
                                     fg=TEXT, insertbackground=TEXT,
                                     relief="flat")
        self.entry_target.pack(fill="x", padx=40, ipady=8, pady=(2, 12))
        self.entry_target.focus_set()
 
        self.entry_amt = self._amount_field()
        primary_btn(self, "Confirm Transfer",
                    self._confirm, ACCENT).pack(padx=40, fill="x")
 
    def _confirm(self):
        target_name = self.entry_target.get().strip()
        amount      = self._parse_amount(self.entry_amt)
        if amount is None:
            return
 
        if not target_name:
            messagebox.showerror("Missing", "Enter recipient username.", parent=self)
            return
        if target_name == self.user.username:
            messagebox.showerror("Error", "Cannot transfer to yourself.", parent=self)
            return
 
        target_user = self.db.get_user(target_name)
        if not target_user:
            messagebox.showerror("Not Found",
                                 f"User '{target_name}' not found.", parent=self)
            return
 
        success = self.user.wallet.transfer(amount, target_user.wallet,
                                              self.user.username, target_name)
        if success:
            self.refresh_cb()          # ← update balance + history NOW
            messagebox.showinfo("Success",
                                f"${amount:,.2f} sent to '{target_name}'.",
                                parent=self)
            self.destroy()
        else:
            messagebox.showerror("Failed",
                                 "Insufficient balance or invalid amount.",
                                 parent=self)
 

def launch_app(db):
    App(db)