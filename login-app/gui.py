import tkinter as tk
from tkinter import ttk

from db import UserDatabase
from validators import validate_email, validate_password


class LoginApp:
    def __init__(self, root: tk.Tk, db: UserDatabase | None = None) -> None:
        self.root = root
        self.db = db or UserDatabase()
        self.root.title("Account Portal")
        self.root.minsize(440, 450)
        self.root.resizable(True, True)

        self.container = ttk.Frame(self.root, padding=20)
        self.container.pack(fill=tk.BOTH, expand=True)

        self._build_auth_view()

    def _clear_container(self) -> None:
        for child in self.container.winfo_children():
            child.destroy()

    def _build_auth_view(self) -> None:
        self._clear_container()

        heading = ttk.Label(
            self.container,
            text="Account Portal",
            font=("TkDefaultFont", 16, "bold"),
        )
        heading.pack(pady=(0, 12))

        self.notebook = ttk.Notebook(self.container)
        self.notebook.pack(fill=tk.X)

        login_tab = ttk.Frame(self.notebook, padding=14)
        register_tab = ttk.Frame(self.notebook, padding=14)
        self.notebook.add(login_tab, text="Log In")
        self.notebook.add(register_tab, text="Create Account")

        self._build_login_tab(login_tab)
        self._build_register_tab(register_tab)

        self.status_label = ttk.Label(
            self.container,
            text="",
            wraplength=380,
            justify=tk.CENTER,
            anchor=tk.CENTER,
        )
        self.status_label.pack(fill=tk.X, pady=(12, 4))

    def _build_login_tab(self, parent: ttk.Frame) -> None:
        ttk.Label(parent, text="Email:").pack(anchor=tk.W)
        self.login_email_var = tk.StringVar()
        email_entry = ttk.Entry(parent, textvariable=self.login_email_var, width=40)
        email_entry.pack(fill=tk.X, pady=(2, 10))
        email_entry.bind("<Return>", lambda _event: self._handle_login())

        ttk.Label(parent, text="Password:").pack(anchor=tk.W)
        self.login_password_var = tk.StringVar()
        self.login_password_entry = ttk.Entry(
            parent, textvariable=self.login_password_var, show="*", width=40
        )
        self.login_password_entry.pack(fill=tk.X, pady=(2, 8))
        self.login_password_entry.bind("<Return>", lambda _event: self._handle_login())

        self.login_show_pw = tk.BooleanVar(value=False)
        ttk.Checkbutton(
            parent,
            text="Show password",
            variable=self.login_show_pw,
            command=lambda: self.login_password_entry.config(
                show="" if self.login_show_pw.get() else "*"
            ),
        ).pack(anchor=tk.W, pady=(0, 12))

        ttk.Button(parent, text="Log In", command=self._handle_login).pack(
            fill=tk.X, ipady=4
        )

    def _build_register_tab(self, parent: ttk.Frame) -> None:
        ttk.Label(parent, text="Email:").pack(anchor=tk.W)
        self.reg_email_var = tk.StringVar()
        email_entry = ttk.Entry(parent, textvariable=self.reg_email_var, width=40)
        email_entry.pack(fill=tk.X, pady=(2, 10))
        email_entry.bind("<Return>", lambda _event: self._handle_register())

        ttk.Label(parent, text="Password:").pack(anchor=tk.W)
        self.reg_password_var = tk.StringVar()
        self.reg_password_entry = ttk.Entry(
            parent, textvariable=self.reg_password_var, show="*", width=40
        )
        self.reg_password_entry.pack(fill=tk.X, pady=(2, 8))
        self.reg_password_entry.bind("<Return>", lambda _event: self._handle_register())

        self.reg_show_pw = tk.BooleanVar(value=False)
        ttk.Checkbutton(
            parent,
            text="Show password",
            variable=self.reg_show_pw,
            command=lambda: self.reg_password_entry.config(
                show="" if self.reg_show_pw.get() else "*"
            ),
        ).pack(anchor=tk.W, pady=(0, 12))

        ttk.Button(
            parent, text="Create Account", command=self._handle_register
        ).pack(fill=tk.X, ipady=4)

    def _set_status(self, message: str, is_error: bool = False) -> None:
        color = "#b00020" if is_error else "#1b5e20"
        self.status_label.config(text=message, foreground=color)

    def _handle_login(self) -> None:
        email = self.login_email_var.get().strip()
        password = self.login_password_var.get()

        if self.db.verify_login(email, password):
            self._build_welcome_view(email)
        else:
            self._set_status("Invalid email or password.", is_error=True)

    def _handle_register(self) -> None:
        raw_email = self.reg_email_var.get()
        password = self.reg_password_var.get()

        try:
            normalized_email = validate_email(raw_email)
            validate_password(password)
            self.db.create_user(normalized_email, password)
        except ValueError as exc:
            self._set_status(str(exc), is_error=True)
            return

        self.reg_email_var.set("")
        self.reg_password_var.set("")
        label_email = normalized_email if normalized_email else "(empty)"
        self._set_status(
            f"Account created for {label_email}.",
            is_error=False,
        )
        self.notebook.select(0)
        self.login_email_var.set(normalized_email)

    def _build_welcome_view(self, email: str) -> None:
        self._clear_container()

        ttk.Label(
            self.container,
            text="Welcome!",
            font=("TkDefaultFont", 18, "bold"),
        ).pack(pady=(30, 10))

        ttk.Label(
            self.container,
            text=f"Signed in as {email}",
            font=("TkDefaultFont", 11),
        ).pack(pady=(0, 24))

        ttk.Button(
            self.container,
            text="Log Out",
            command=self._build_auth_view,
        ).pack(ipadx=16, ipady=4)


def run_app() -> None:
    root = tk.Tk()
    LoginApp(root)
    root.mainloop()
