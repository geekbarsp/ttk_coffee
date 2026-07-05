import tkinter as tk
from tkinter import messagebox
from tkinter import ttk


APP_TITLE = "BR058 Coffee"
TAX_RATE = 0.12
PAYMENT_METHODS = (
    "Pay at Cashier",
    "Cash",
    "Credit / Debit Card",
    "GCash",
    "Maya",
    "Bank Transfer",
)


MENU_ITEMS = [
    {"name": "Americano", "category": "Coffee", "price": 95.00},
    {"name": "Cafe Latte", "category": "Coffee", "price": 125.00},
    {"name": "Cappuccino", "category": "Coffee", "price": 130.00},
    {"name": "Caramel Macchiato", "category": "Coffee", "price": 150.00},
    {"name": "Mocha Frappe", "category": "Cold Coffee", "price": 165.00},
    {"name": "Cold Brew", "category": "Cold Coffee", "price": 140.00},
    {"name": "Spanish Latte", "category": "Specialty", "price": 155.00},
    {"name": "Matcha Latte", "category": "Non-Coffee", "price": 145.00},
    {"name": "Chocolate Croissant", "category": "Pastry", "price": 85.00},
    {"name": "Blueberry Muffin", "category": "Pastry", "price": 75.00},
]


THEME_PALETTES = {
    "Warm Coffee": {
        "root": "#f5efe6",
        "panel": "#fffaf2",
        "sidebar": "#3b2418",
        "text": "#2b1a12",
        "muted": "#80675a",
        "metric": "#5a321f",
        "sidebar_text": "#f8e9d2",
        "sidebar_muted": "#d5bfa7",
        "coffee": "#7b4b2a",
        "coffee_active": "#9a6337",
        "coffee_pressed": "#5a321f",
        "accent": "#c27a39",
        "accent_active": "#d8904f",
        "accent_pressed": "#9b5727",
        "danger": "#9b3f32",
        "danger_active": "#b65042",
        "danger_pressed": "#742f26",
        "tree": "#fffdf8",
    },
    "Dark Roast": {
        "root": "#1f1a17",
        "panel": "#2c241f",
        "sidebar": "#120d0a",
        "text": "#f8eadb",
        "muted": "#c8aa92",
        "metric": "#f0c27a",
        "sidebar_text": "#f8eadb",
        "sidebar_muted": "#b99a82",
        "coffee": "#5c3a28",
        "coffee_active": "#754a32",
        "coffee_pressed": "#3b2418",
        "accent": "#d08a3f",
        "accent_active": "#e39a4d",
        "accent_pressed": "#9e5d2d",
        "danger": "#a94a3c",
        "danger_active": "#c45a4a",
        "danger_pressed": "#79342a",
        "tree": "#332923",
    },
    "Cream Latte": {
        "root": "#f7f2e8",
        "panel": "#fffdf7",
        "sidebar": "#584236",
        "text": "#30231d",
        "muted": "#7d6b5c",
        "metric": "#7b4b2a",
        "sidebar_text": "#fff4e4",
        "sidebar_muted": "#e6d3be",
        "coffee": "#80634f",
        "coffee_active": "#97745c",
        "coffee_pressed": "#5e4738",
        "accent": "#b96f37",
        "accent_active": "#cf8347",
        "accent_pressed": "#8b5029",
        "danger": "#9a463a",
        "danger_active": "#b7584a",
        "danger_pressed": "#74342c",
        "tree": "#fffaf0",
    },
    "Caramel Classic": {
        "root": "#f4eadb",
        "panel": "#fff8ed",
        "sidebar": "#4b2f20",
        "text": "#2d1d14",
        "muted": "#745a49",
        "metric": "#8f4f22",
        "sidebar_text": "#fff1dc",
        "sidebar_muted": "#dec0a0",
        "coffee": "#6f432a",
        "coffee_active": "#875536",
        "coffee_pressed": "#4f2f1e",
        "accent": "#c56f2d",
        "accent_active": "#dc813d",
        "accent_pressed": "#914d21",
        "danger": "#9c3e35",
        "danger_active": "#b84f43",
        "danger_pressed": "#713029",
        "tree": "#fffaf3",
    },
}


class BR048CoffeeApp(tk.Tk):
    """Main application controller."""

    def __init__(self):
        super().__init__()
        self.title(APP_TITLE)
        self.geometry("1180x720")
        self.minsize(1040, 650)
        self.configure(bg="#f5efe6")

        self.cart = []
        self.customers = [
            {"name": "Walk-in Customer", "contact": "N/A"},
            {"name": "Maya Santos", "contact": "0917-555-2104"},
            {"name": "Rico Dela Cruz", "contact": "0998-120-8821"},
        ]
        self.inventory = [
            {"item": "Arabica Beans", "unit": "kg", "stock": 18, "status": "Good"},
            {"item": "Robusta Beans", "unit": "kg", "stock": 12, "status": "Good"},
            {"item": "Fresh Milk", "unit": "liters", "stock": 24, "status": "Good"},
            {"item": "Oat Milk", "unit": "liters", "stock": 9, "status": "Low"},
            {"item": "Caramel Syrup", "unit": "bottles", "stock": 7, "status": "Good"},
            {"item": "Chocolate Sauce", "unit": "bottles", "stock": 6, "status": "Good"},
            {"item": "Paper Cups", "unit": "packs", "stock": 14, "status": "Good"},
        ]
        self.sales = [
            {"date": "2026-07-01", "orders": 34, "total": 8425.00, "payment": "Mixed"},
            {"date": "2026-07-02", "orders": 41, "total": 10380.00, "payment": "Mixed"},
            {"date": "2026-07-03", "orders": 28, "total": 7215.00, "payment": "Mixed"},
        ]

        self.cashier_name = tk.StringVar(value="Admin Cashier")
        self.theme_label = tk.StringVar(value="Warm Coffee")
        self.current_role = None
        self.current_username = None

        self.style = ttk.Style(self)
        self._configure_styles()
        self.active_view = None
        self.show_login()

    def _configure_styles(self):
        style = self.style
        style.theme_use("clam")
        palette = THEME_PALETTES.get(self.theme_label.get(), THEME_PALETTES["Warm Coffee"])
        self.configure(bg=palette["root"])

        style.configure("Root.TFrame", background=palette["root"])
        style.configure("Panel.TFrame", background=palette["panel"])
        style.configure("Sidebar.TFrame", background=palette["sidebar"])
        style.configure("Card.TFrame", background=palette["panel"], relief="flat")

        style.configure("Title.TLabel", background=palette["root"], foreground=palette["text"], font=("Segoe UI", 22, "bold"))
        style.configure("PageTitle.TLabel", background=palette["panel"], foreground=palette["text"], font=("Segoe UI", 20, "bold"))
        style.configure("Subtitle.TLabel", background=palette["root"], foreground=palette["muted"], font=("Segoe UI", 10))
        style.configure("PanelText.TLabel", background=palette["panel"], foreground=palette["text"], font=("Segoe UI", 10))
        style.configure("PanelMuted.TLabel", background=palette["panel"], foreground=palette["muted"], font=("Segoe UI", 9))
        style.configure("Metric.TLabel", background=palette["panel"], foreground=palette["metric"], font=("Segoe UI", 24, "bold"))
        style.configure("SidebarTitle.TLabel", background=palette["sidebar"], foreground=palette["sidebar_text"], font=("Segoe UI", 17, "bold"))
        style.configure("SidebarText.TLabel", background=palette["sidebar"], foreground=palette["sidebar_muted"], font=("Segoe UI", 9))

        style.configure("Coffee.TButton", background=palette["coffee"], foreground="#fff8ed", font=("Segoe UI", 10, "bold"), padding=(14, 8))
        style.map("Coffee.TButton", background=[("active", palette["coffee_active"]), ("pressed", palette["coffee_pressed"])])

        style.configure("Accent.TButton", background=palette["accent"], foreground="#fffaf2", font=("Segoe UI", 10, "bold"), padding=(14, 8))
        style.map("Accent.TButton", background=[("active", palette["accent_active"]), ("pressed", palette["accent_pressed"])])

        style.configure("Danger.TButton", background=palette["danger"], foreground="#fffaf2", font=("Segoe UI", 10, "bold"), padding=(12, 8))
        style.map("Danger.TButton", background=[("active", palette["danger_active"]), ("pressed", palette["danger_pressed"])])

        style.configure("Nav.TButton", background=palette["sidebar"], foreground=palette["sidebar_text"], anchor="w", font=("Segoe UI", 10), padding=(16, 10))
        style.map("Nav.TButton", background=[("active", palette["coffee_active"]), ("pressed", palette["coffee_pressed"])])

        style.configure("Active.Nav.TButton", background=palette["accent"], foreground="#fffaf2", anchor="w", font=("Segoe UI", 10, "bold"), padding=(16, 10))
        style.map("Active.Nav.TButton", background=[("active", palette["accent_active"])])

        style.configure("Treeview", background=palette["tree"], foreground=palette["text"], rowheight=30, fieldbackground=palette["tree"], font=("Segoe UI", 10))
        style.configure("Treeview.Heading", background=palette["coffee_pressed"], foreground="#fff8ed", font=("Segoe UI", 10, "bold"))
        style.map("Treeview", background=[("selected", palette["accent"])], foreground=[("selected", "#ffffff")])

        style.configure("TEntry", padding=6, fieldbackground=palette["tree"], foreground=palette["text"])
        style.configure("TCombobox", padding=5, fieldbackground=palette["tree"], foreground=palette["text"])
        style.configure("TSpinbox", padding=5)

    def clear_window(self):
        for widget in self.winfo_children():
            widget.destroy()

    def show_login(self):
        self.clear_window()
        self.current_role = None
        self.current_username = None
        self.active_view = LoginPage(self, self.handle_login)
        self.active_view.pack(fill="both", expand=True)

    def handle_login(self, username, password):
        if username == "admin" and password == "admin123":
            self.current_role = "admin"
            self.current_username = username
            self.show_main_app()
        elif username == "user" and password == "user123":
            self.current_role = "customer"
            self.current_username = username
            self.show_main_app()
        else:
            messagebox.showerror("Login Failed", "Invalid username or password.")

    def show_main_app(self):
        self.clear_window()
        self.active_view = MainShell(self)
        self.active_view.pack(fill="both", expand=True)

    def add_to_cart(self, item_name, quantity):
        item = next((menu_item for menu_item in MENU_ITEMS if menu_item["name"] == item_name), None)
        if not item:
            return

        for cart_item in self.cart:
            if cart_item["name"] == item_name:
                cart_item["qty"] += quantity
                cart_item["total"] = cart_item["qty"] * cart_item["price"]
                return

        self.cart.append(
            {
                "name": item["name"],
                "price": item["price"],
                "qty": quantity,
                "total": item["price"] * quantity,
            }
        )

    def cart_subtotal(self):
        return sum(item["total"] for item in self.cart)


class LoginPage(ttk.Frame):
    def __init__(self, app, login_callback):
        super().__init__(app, style="Root.TFrame")
        self.app = app
        self.login_callback = login_callback

        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=1)

        card = ttk.Frame(self, style="Card.TFrame", padding=36)
        card.grid(row=0, column=0, sticky="nsew", padx=320, pady=95)
        card.columnconfigure(0, weight=1)

        ttk.Label(card, text=APP_TITLE, style="PageTitle.TLabel").grid(row=0, column=0, sticky="w")
        ttk.Label(card, text="Coffee shop management login", style="PanelMuted.TLabel").grid(row=1, column=0, sticky="w", pady=(4, 26))

        ttk.Label(card, text="Username", style="PanelText.TLabel").grid(row=2, column=0, sticky="w")
        self.username_entry = ttk.Entry(card, font=("Segoe UI", 11))
        self.username_entry.grid(row=3, column=0, sticky="ew", pady=(6, 16))

        ttk.Label(card, text="Password", style="PanelText.TLabel").grid(row=4, column=0, sticky="w")
        self.password_entry = ttk.Entry(card, show="*", font=("Segoe UI", 11))
        self.password_entry.grid(row=5, column=0, sticky="ew", pady=(6, 18))

        login_btn = ttk.Button(card, text="Login", style="Accent.TButton", command=self.login)
        login_btn.grid(row=6, column=0, sticky="ew")

        account_text = "Admin: admin / admin123\nCustomer: user / user123"
        ttk.Label(card, text=account_text, style="PanelMuted.TLabel").grid(row=7, column=0, sticky="w", pady=(18, 0))

        self.username_entry.insert(0, "admin")
        self.password_entry.insert(0, "admin123")
        self.username_entry.focus_set()
        self.password_entry.bind("<Return>", lambda _event: self.login())

    def login(self):
        self.login_callback(self.username_entry.get().strip(), self.password_entry.get().strip())


class MainShell(ttk.Frame):
    def __init__(self, app):
        super().__init__(app, style="Root.TFrame")
        self.app = app
        self.nav_buttons = {}
        self.pages = {}

        self.columnconfigure(1, weight=1)
        self.rowconfigure(0, weight=1)

        self.sidebar = ttk.Frame(self, style="Sidebar.TFrame", padding=(18, 22))
        self.sidebar.grid(row=0, column=0, sticky="ns")
        self.sidebar.rowconfigure(13, weight=1)

        ttk.Label(self.sidebar, text=APP_TITLE, style="SidebarTitle.TLabel").grid(row=0, column=0, sticky="w", pady=(0, 2))
        subtitle = "Point of Sale System" if self.app.current_role == "admin" else "Self Checkout"
        ttk.Label(self.sidebar, text=subtitle, style="SidebarText.TLabel").grid(row=1, column=0, sticky="w", pady=(0, 18))

        self.content_wrap = ttk.Frame(self, style="Root.TFrame", padding=(22, 18))
        self.content_wrap.grid(row=0, column=1, sticky="nsew")
        self.content_wrap.columnconfigure(0, weight=1)
        self.content_wrap.rowconfigure(1, weight=1)

        self.header = ttk.Frame(self.content_wrap, style="Root.TFrame")
        self.header.grid(row=0, column=0, sticky="ew", pady=(0, 14))
        self.header.columnconfigure(0, weight=1)

        self.header_title = ttk.Label(self.header, text="Dashboard", style="Title.TLabel")
        self.header_title.grid(row=0, column=0, sticky="w")
        self.header_info = ttk.Label(self.header, text="", style="Subtitle.TLabel")
        self.header_info.grid(row=1, column=0, sticky="w", pady=(3, 0))

        ttk.Button(self.header, text="Logout", style="Danger.TButton", command=self.app.show_login).grid(row=0, column=1, rowspan=2, sticky="e")

        self.page_holder = ttk.Frame(self.content_wrap, style="Root.TFrame")
        self.page_holder.grid(row=1, column=0, sticky="nsew")
        self.page_holder.columnconfigure(0, weight=1)
        self.page_holder.rowconfigure(0, weight=1)

        self._build_navigation()
        self._build_pages()
        self.default_page = "Dashboard" if self.app.current_role == "admin" else "Menu"
        self.show_page(self.default_page)

    def _build_navigation(self):
        admin_nav_items = [
            ("Dashboard", "Index / Main"),
            ("Menu", "Menu"),
            ("Order", "Order"),
            ("Cart", "Cart"),
            ("Checkout", "Checkout"),
            ("Customers", "Customers"),
            ("Inventory", "Inventory"),
            ("Reports", "Sales / Reports"),
            ("Settings", "Settings"),
            ("About", "About"),
        ]
        customer_nav_items = [
            ("Menu", "Menu"),
            ("Order", "Order"),
            ("Cart", "Cart"),
            ("Checkout", "Checkout"),
            ("About", "About"),
        ]
        nav_items = admin_nav_items if self.app.current_role == "admin" else customer_nav_items

        for index, (page_key, label) in enumerate(nav_items, start=2):
            button = ttk.Button(self.sidebar, text=label, style="Nav.TButton", command=lambda key=page_key: self.show_page(key))
            button.grid(row=index, column=0, sticky="ew", pady=3)
            self.nav_buttons[page_key] = button

    def _build_pages(self):
        all_page_classes = {
            "Dashboard": DashboardPage,
            "Menu": MenuPage,
            "Order": OrderPage,
            "Cart": CartPage,
            "Checkout": CheckoutPage,
            "Customers": CustomersPage,
            "Inventory": InventoryPage,
            "Reports": ReportsPage,
            "Settings": SettingsPage,
            "About": AboutPage,
        }
        allowed_pages = list(self.nav_buttons.keys())

        for page_name in allowed_pages:
            page_class = all_page_classes[page_name]
            page = page_class(self.page_holder, self.app, self)
            page.grid(row=0, column=0, sticky="nsew")
            self.pages[page_name] = page

    def show_page(self, page_name):
        if page_name not in self.pages:
            messagebox.showwarning("Access Restricted", "This page is not available for this account.")
            return
        page = self.pages[page_name]
        page.tkraise()

        for key, button in self.nav_buttons.items():
            button.configure(style="Active.Nav.TButton" if key == page_name else "Nav.TButton")

        title = "Index / Main Dashboard" if page_name == "Dashboard" else page_name
        self.header_title.configure(text=title)
        self.update_header_info()

        if hasattr(page, "refresh"):
            page.refresh()

    def update_header_info(self):
        if self.app.current_role == "admin":
            user_text = f"Cashier: {self.app.cashier_name.get()}"
        else:
            user_text = f"Customer account: {self.app.current_username}"
        text = f"{user_text}  |  Theme: {self.app.theme_label.get()}  |  Cart items: {len(self.app.cart)}"
        self.header_info.configure(text=text)


class Page(ttk.Frame):
    def __init__(self, parent, app, shell):
        super().__init__(parent, style="Panel.TFrame", padding=18)
        self.app = app
        self.shell = shell
        self.columnconfigure(0, weight=1)
        self.rowconfigure(1, weight=1)

    def add_page_title(self, title, subtitle):
        header = ttk.Frame(self, style="Panel.TFrame")
        header.grid(row=0, column=0, sticky="ew", pady=(0, 10))
        ttk.Label(header, text=title, style="PageTitle.TLabel").grid(row=0, column=0, sticky="w")
        ttk.Label(header, text=subtitle, style="PanelMuted.TLabel").grid(row=1, column=0, sticky="w", pady=(4, 0))

    def money(self, value):
        return f"PHP {value:,.2f}"

    def make_tree(self, columns, headings, widths):
        tree = ttk.Treeview(self, columns=columns, show="headings", height=12)
        for column, heading, width in zip(columns, headings, widths):
            tree.heading(column, text=heading)
            tree.column(column, width=width, anchor="center")
        return tree


class DashboardPage(Page):
    def __init__(self, parent, app, shell):
        super().__init__(parent, app, shell)
        self.add_page_title("Welcome to BR048 Coffee", "Quick overview of today's shop activity.")

        metrics = ttk.Frame(self, style="Panel.TFrame")
        metrics.grid(row=1, column=0, sticky="nsew", pady=(20, 0))
        for column in range(4):
            metrics.columnconfigure(column, weight=1)

        self.cart_metric = self._metric_card(metrics, 0, "Cart Items", "0")
        self.sales_metric = self._metric_card(metrics, 1, "Today's Sales", "PHP 0.00")
        self.customers_metric = self._metric_card(metrics, 2, "Customers", "0")
        self.inventory_metric = self._metric_card(metrics, 3, "Inventory Lines", "0")

        actions = ttk.Frame(self, style="Panel.TFrame")
        actions.grid(row=2, column=0, sticky="ew", pady=(26, 0))
        ttk.Button(actions, text="New Order", style="Accent.TButton", command=lambda: shell.show_page("Order")).grid(row=0, column=0, padx=(0, 10))
        ttk.Button(actions, text="View Cart", style="Coffee.TButton", command=lambda: shell.show_page("Cart")).grid(row=0, column=1, padx=(0, 10))
        ttk.Button(actions, text="Checkout", style="Coffee.TButton", command=lambda: shell.show_page("Checkout")).grid(row=0, column=2)

    def _metric_card(self, parent, column, label, value):
        frame = ttk.Frame(parent, style="Card.TFrame", padding=18)
        frame.grid(row=0, column=column, sticky="ew", padx=8)
        ttk.Label(frame, text=label, style="PanelMuted.TLabel").grid(row=0, column=0, sticky="w")
        value_label = ttk.Label(frame, text=value, style="Metric.TLabel")
        value_label.grid(row=1, column=0, sticky="w", pady=(8, 0))
        return value_label

    def refresh(self):
        today_total = self.app.sales[-1]["total"] if self.app.sales else 0
        self.cart_metric.configure(text=str(len(self.app.cart)))
        self.sales_metric.configure(text=self.money(today_total))
        self.customers_metric.configure(text=str(len(self.app.customers)))
        self.inventory_metric.configure(text=str(len(self.app.inventory)))


class MenuPage(Page):
    def __init__(self, parent, app, shell):
        super().__init__(parent, app, shell)
        self.add_page_title("Coffee Menu", "Browse available drinks and pastries.")

        self.tree = self.make_tree(("name", "category", "price"), ("Item", "Category", "Price"), (260, 160, 120))
        self.tree.grid(row=1, column=0, sticky="nsew", pady=(20, 10))

        actions = ttk.Frame(self, style="Panel.TFrame")
        actions.grid(row=2, column=0, sticky="ew")
        ttk.Label(actions, text="Quantity", style="PanelText.TLabel").grid(row=0, column=0, padx=(0, 8))
        self.qty = ttk.Spinbox(actions, from_=1, to=25, width=8)
        self.qty.set(1)
        self.qty.grid(row=0, column=1, padx=(0, 10))
        ttk.Button(actions, text="Add Selected to Cart", style="Accent.TButton", command=self.add_selected).grid(row=0, column=2)
        ttk.Button(actions, text="Go to Order Page", style="Coffee.TButton", command=lambda: shell.show_page("Order")).grid(row=0, column=3, padx=(10, 0))

        self.refresh()

    def refresh(self):
        self.tree.delete(*self.tree.get_children())
        for item in MENU_ITEMS:
            self.tree.insert("", "end", values=(item["name"], item["category"], self.money(item["price"])))

    def add_selected(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("No Item Selected", "Please select a menu item first.")
            return
        name = self.tree.item(selected[0], "values")[0]
        try:
            quantity = int(self.qty.get())
        except ValueError:
            messagebox.showerror("Invalid Quantity", "Quantity must be a number.")
            return
        if quantity < 1:
            messagebox.showerror("Invalid Quantity", "Quantity must be at least 1.")
            return
        self.app.add_to_cart(name, quantity)
        self.shell.update_header_info()
        messagebox.showinfo("Added to Cart", f"{quantity} x {name} added to cart.")


class OrderPage(Page):
    def __init__(self, parent, app, shell):
        super().__init__(parent, app, shell)
        self.add_page_title("Order Page", "Create a new coffee order.")

        form = ttk.Frame(self, style="Card.TFrame", padding=22)
        form.grid(row=1, column=0, sticky="new", pady=(22, 0))
        form.columnconfigure(1, weight=1)

        ttk.Label(form, text="Coffee Item", style="PanelText.TLabel").grid(row=0, column=0, sticky="w", padx=(0, 12), pady=8)
        self.item_var = tk.StringVar(value=MENU_ITEMS[0]["name"])
        self.item_combo = ttk.Combobox(form, textvariable=self.item_var, values=[item["name"] for item in MENU_ITEMS], state="readonly")
        self.item_combo.grid(row=0, column=1, sticky="ew", pady=8)
        self.item_combo.bind("<<ComboboxSelected>>", lambda _event: self.update_price())

        ttk.Label(form, text="Quantity", style="PanelText.TLabel").grid(row=1, column=0, sticky="w", padx=(0, 12), pady=8)
        self.qty_spin = ttk.Spinbox(form, from_=1, to=50, width=10, command=self.update_price)
        self.qty_spin.set(1)
        self.qty_spin.grid(row=1, column=1, sticky="w", pady=8)
        self.qty_spin.bind("<KeyRelease>", lambda _event: self.update_price())

        ttk.Label(form, text="Estimated Total", style="PanelText.TLabel").grid(row=2, column=0, sticky="w", padx=(0, 12), pady=8)
        self.price_label = ttk.Label(form, text="", style="Metric.TLabel")
        self.price_label.grid(row=2, column=1, sticky="w", pady=8)

        ttk.Button(form, text="Add to Cart", style="Accent.TButton", command=self.add_order).grid(row=3, column=1, sticky="w", pady=(14, 0))
        self.update_price()

    def update_price(self):
        item = next((menu_item for menu_item in MENU_ITEMS if menu_item["name"] == self.item_var.get()), MENU_ITEMS[0])
        try:
            quantity = int(self.qty_spin.get())
        except ValueError:
            quantity = 1
        self.price_label.configure(text=self.money(item["price"] * max(quantity, 1)))

    def add_order(self):
        try:
            quantity = int(self.qty_spin.get())
        except ValueError:
            messagebox.showerror("Invalid Quantity", "Please enter a valid quantity.")
            return
        if quantity < 1:
            messagebox.showerror("Invalid Quantity", "Quantity must be at least 1.")
            return
        self.app.add_to_cart(self.item_var.get(), quantity)
        self.shell.update_header_info()
        messagebox.showinfo("Order Added", "The order was added to the cart.")


class CartPage(Page):
    def __init__(self, parent, app, shell):
        super().__init__(parent, app, shell)
        self.add_page_title("Cart Page", "Review selected orders before checkout.")

        self.tree = self.make_tree(("item", "qty", "price", "total"), ("Item", "Qty", "Price", "Total"), (260, 80, 120, 140))
        self.tree.grid(row=1, column=0, sticky="nsew", pady=(20, 10))

        footer = ttk.Frame(self, style="Panel.TFrame")
        footer.grid(row=2, column=0, sticky="ew")
        footer.columnconfigure(0, weight=1)
        self.total_label = ttk.Label(footer, text="", style="Metric.TLabel")
        self.total_label.grid(row=0, column=0, sticky="w")
        ttk.Button(footer, text="Remove Selected", style="Danger.TButton", command=self.remove_selected).grid(row=0, column=1, padx=8)
        ttk.Button(footer, text="Clear Cart", style="Coffee.TButton", command=self.clear_cart).grid(row=0, column=2, padx=8)
        ttk.Button(footer, text="Checkout", style="Accent.TButton", command=lambda: shell.show_page("Checkout")).grid(row=0, column=3, padx=(8, 0))

    def refresh(self):
        self.tree.delete(*self.tree.get_children())
        for index, item in enumerate(self.app.cart):
            self.tree.insert("", "end", iid=str(index), values=(item["name"], item["qty"], self.money(item["price"]), self.money(item["total"])))
        self.total_label.configure(text=f"Cart Total: {self.money(self.app.cart_subtotal())}")

    def remove_selected(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("No Selection", "Please select a cart item to remove.")
            return
        index = int(selected[0])
        self.app.cart.pop(index)
        self.refresh()
        self.shell.update_header_info()

    def clear_cart(self):
        if not self.app.cart:
            return
        if messagebox.askyesno("Clear Cart", "Remove all items from the cart?"):
            self.app.cart.clear()
            self.refresh()
            self.shell.update_header_info()


class CheckoutPage(Page):
    def __init__(self, parent, app, shell):
        super().__init__(parent, app, shell)
        self.add_page_title("Checkout Page", "Calculate subtotal, tax, and total payment.")

        box = ttk.Frame(self, style="Card.TFrame", padding=24)
        box.grid(row=1, column=0, sticky="new", pady=(22, 0))
        box.columnconfigure(1, weight=1)

        ttk.Label(box, text="Customer Name", style="PanelText.TLabel").grid(row=0, column=0, sticky="w", pady=8, padx=(0, 12))
        self.customer_var = tk.StringVar()
        self.customer_entry = ttk.Entry(box, textvariable=self.customer_var)
        self.customer_entry.grid(row=0, column=1, sticky="ew", pady=8)
        self.customer_entry.bind("<KeyRelease>", self.update_customer_suggestions)
        self.customer_entry.bind("<Down>", self.focus_suggestion_box)
        self.customer_entry.bind("<Escape>", lambda _event: self.hide_customer_suggestions())

        self.suggestion_box = tk.Listbox(
            box,
            height=4,
            activestyle="dotbox",
            borderwidth=1,
            highlightthickness=0,
            exportselection=False,
            font=("Segoe UI", 10),
        )
        self.suggestion_box.grid(row=1, column=1, sticky="ew", pady=(0, 6))
        self.suggestion_box.grid_remove()
        self.suggestion_box.bind("<ButtonRelease-1>", self.use_selected_customer)
        self.suggestion_box.bind("<Return>", self.use_selected_customer)
        self.suggestion_box.bind("<Escape>", lambda _event: self.hide_customer_suggestions())
        ttk.Label(box, text="Type a new or returning customer name.", style="PanelMuted.TLabel").grid(row=2, column=1, sticky="w")

        ttk.Label(box, text="Payment Method", style="PanelText.TLabel").grid(row=3, column=0, sticky="w", pady=8, padx=(0, 12))
        self.payment_var = tk.StringVar(value=PAYMENT_METHODS[0])
        self.payment_combo = ttk.Combobox(box, textvariable=self.payment_var, values=PAYMENT_METHODS, state="readonly")
        self.payment_combo.grid(row=3, column=1, sticky="ew", pady=8)

        self.subtotal_label = ttk.Label(box, text="", style="PanelText.TLabel")
        self.tax_label = ttk.Label(box, text="", style="PanelText.TLabel")
        self.total_label = ttk.Label(box, text="", style="Metric.TLabel")
        self.subtotal_label.grid(row=4, column=0, columnspan=2, sticky="w", pady=(20, 6))
        self.tax_label.grid(row=5, column=0, columnspan=2, sticky="w", pady=6)
        self.total_label.grid(row=6, column=0, columnspan=2, sticky="w", pady=(8, 18))

        button_text = "Place Self-Checkout Order" if self.app.current_role == "customer" else "Process Payment"
        ttk.Button(box, text=button_text, style="Accent.TButton", command=self.process_payment).grid(row=7, column=0, sticky="w")
        ttk.Button(box, text="Back to Cart", style="Coffee.TButton", command=lambda: shell.show_page("Cart")).grid(row=7, column=1, sticky="w")

    def style_suggestion_box(self):
        palette = THEME_PALETTES.get(self.app.theme_label.get(), THEME_PALETTES["Warm Coffee"])
        self.suggestion_box.configure(
            background=palette["tree"],
            foreground=palette["text"],
            selectbackground=palette["accent"],
            selectforeground="#ffffff",
        )

    def update_customer_suggestions(self, event=None):
        if event and event.keysym in {"Up", "Down", "Return", "Escape", "Tab", "Shift_L", "Shift_R"}:
            return

        query = self.customer_var.get().strip().lower()
        self.suggestion_box.delete(0, tk.END)
        if not query:
            self.hide_customer_suggestions()
            return

        matches = [
            customer["name"]
            for customer in self.app.customers
            if query in customer["name"].lower()
        ]
        if not matches:
            self.hide_customer_suggestions()
            return

        for name in matches[:5]:
            self.suggestion_box.insert(tk.END, name)
        self.suggestion_box.selection_set(0)
        self.suggestion_box.grid()

    def focus_suggestion_box(self, event=None):
        if self.suggestion_box.size() == 0:
            return
        self.suggestion_box.focus_set()
        self.suggestion_box.selection_clear(0, tk.END)
        self.suggestion_box.selection_set(0)
        self.suggestion_box.activate(0)
        return "break"

    def use_selected_customer(self, event=None):
        selected = self.suggestion_box.curselection()
        if not selected:
            return
        self.customer_var.set(self.suggestion_box.get(selected[0]))
        self.hide_customer_suggestions()
        self.customer_entry.focus_set()

    def hide_customer_suggestions(self):
        self.suggestion_box.grid_remove()

    def refresh(self):
        self.style_suggestion_box()
        if not self.customer_var.get():
            self.customer_var.set("Walk-in Customer")
        self.hide_customer_suggestions()
        subtotal = self.app.cart_subtotal()
        tax = subtotal * TAX_RATE
        total = subtotal + tax
        self.subtotal_label.configure(text=f"Subtotal: {self.money(subtotal)}")
        self.tax_label.configure(text=f"Tax ({int(TAX_RATE * 100)}%): {self.money(tax)}")
        self.total_label.configure(text=f"Total: {self.money(total)}")

    def process_payment(self):
        if not self.app.cart:
            messagebox.showwarning("Empty Cart", "Please add items to the cart before checkout.")
            return
        customer_name = self.customer_var.get().strip()
        if not customer_name:
            messagebox.showerror("Missing Customer", "Please type the customer name.")
            self.customer_entry.focus_set()
            return
        existing_names = [customer["name"].lower() for customer in self.app.customers]
        if customer_name.lower() not in existing_names:
            self.app.customers.append({"name": customer_name, "contact": "Added during checkout"})
        self.hide_customer_suggestions()
        payment_method = self.payment_var.get()
        subtotal = self.app.cart_subtotal()
        total = subtotal + (subtotal * TAX_RATE)
        self.app.sales.append({"date": "2026-07-03", "orders": 1, "total": total, "payment": payment_method})
        self.app.cart.clear()
        self.refresh()
        self.shell.update_header_info()
        if payment_method == "Pay at Cashier":
            message = f"Order placed successfully.\nPlease pay at the cashier.\nTotal due: {self.money(total)}"
        else:
            message = f"Payment processed successfully.\nMethod: {payment_method}\nTotal paid: {self.money(total)}"
        messagebox.showinfo("Checkout Complete", message)
        self.shell.show_page(self.shell.default_page)


class CustomersPage(Page):
    def __init__(self, parent, app, shell):
        super().__init__(parent, app, shell)
        self.add_page_title("Customers Page", "Add and view customer records.")

        form = ttk.Frame(self, style="Card.TFrame", padding=18)
        form.grid(row=1, column=0, sticky="ew", pady=(20, 10))
        form.columnconfigure(1, weight=1)
        form.columnconfigure(3, weight=1)

        ttk.Label(form, text="Name", style="PanelText.TLabel").grid(row=0, column=0, padx=(0, 8))
        self.name_entry = ttk.Entry(form)
        self.name_entry.grid(row=0, column=1, sticky="ew", padx=(0, 16))

        ttk.Label(form, text="Contact", style="PanelText.TLabel").grid(row=0, column=2, padx=(0, 8))
        self.contact_entry = ttk.Entry(form)
        self.contact_entry.grid(row=0, column=3, sticky="ew", padx=(0, 16))

        ttk.Button(form, text="Add Customer", style="Accent.TButton", command=self.add_customer).grid(row=0, column=4)

        self.tree = self.make_tree(("name", "contact"), ("Customer Name", "Contact Number"), (300, 220))
        self.tree.grid(row=2, column=0, sticky="nsew", pady=(8, 0))

    def refresh(self):
        self.tree.delete(*self.tree.get_children())
        for customer in self.app.customers:
            self.tree.insert("", "end", values=(customer["name"], customer["contact"]))

    def add_customer(self):
        name = self.name_entry.get().strip()
        contact = self.contact_entry.get().strip()
        if not name or not contact:
            messagebox.showerror("Missing Details", "Please enter both customer name and contact number.")
            return
        self.app.customers.append({"name": name, "contact": contact})
        self.name_entry.delete(0, tk.END)
        self.contact_entry.delete(0, tk.END)
        self.refresh()
        messagebox.showinfo("Customer Added", "Customer record added successfully.")


class InventoryPage(Page):
    def __init__(self, parent, app, shell):
        super().__init__(parent, app, shell)
        self.add_page_title("Inventory Page", "Track available coffee ingredients and supplies.")

        self.tree = self.make_tree(("item", "unit", "stock", "status"), ("Item", "Unit", "Stock", "Status"), (260, 120, 100, 140))
        self.tree.grid(row=1, column=0, sticky="nsew", pady=(20, 10))

        controls = ttk.Frame(self, style="Panel.TFrame")
        controls.grid(row=2, column=0, sticky="ew")
        ttk.Label(controls, text="Restock Amount", style="PanelText.TLabel").grid(row=0, column=0, padx=(0, 8))
        self.restock_spin = ttk.Spinbox(controls, from_=1, to=100, width=8)
        self.restock_spin.set(5)
        self.restock_spin.grid(row=0, column=1, padx=(0, 10))
        ttk.Button(controls, text="Restock Selected", style="Accent.TButton", command=self.restock_selected).grid(row=0, column=2)

    def refresh(self):
        self.tree.delete(*self.tree.get_children())
        for index, item in enumerate(self.app.inventory):
            self.tree.insert("", "end", iid=str(index), values=(item["item"], item["unit"], item["stock"], item["status"]))

    def restock_selected(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("No Selection", "Please select an inventory item.")
            return
        try:
            amount = int(self.restock_spin.get())
        except ValueError:
            messagebox.showerror("Invalid Amount", "Restock amount must be a number.")
            return
        index = int(selected[0])
        self.app.inventory[index]["stock"] += amount
        self.app.inventory[index]["status"] = "Good" if self.app.inventory[index]["stock"] >= 10 else "Low"
        self.refresh()


class ReportsPage(Page):
    def __init__(self, parent, app, shell):
        super().__init__(parent, app, shell)
        self.add_page_title("Sales / Reports Page", "Sample daily sales reports.")

        self.tree = self.make_tree(("date", "orders", "total", "payment"), ("Date", "Orders", "Sales Total", "Payment"), (160, 100, 150, 180))
        self.tree.grid(row=1, column=0, sticky="nsew", pady=(20, 10))

        footer = ttk.Frame(self, style="Panel.TFrame")
        footer.grid(row=2, column=0, sticky="ew")
        footer.columnconfigure(0, weight=1)
        self.summary_label = ttk.Label(footer, text="", style="Metric.TLabel")
        self.summary_label.grid(row=0, column=0, sticky="w")
        ttk.Button(footer, text="Refresh Report", style="Coffee.TButton", command=self.refresh).grid(row=0, column=1)

    def refresh(self):
        self.tree.delete(*self.tree.get_children())
        grand_total = 0
        total_orders = 0
        for row in self.app.sales:
            grand_total += row["total"]
            total_orders += row["orders"]
            self.tree.insert("", "end", values=(row["date"], row["orders"], self.money(row["total"]), row.get("payment", "Mixed")))
        self.summary_label.configure(text=f"{total_orders} orders | {self.money(grand_total)}")


class SettingsPage(Page):
    def __init__(self, parent, app, shell):
        super().__init__(parent, app, shell)
        self.add_page_title("Settings Page", "Change simple app preferences.")

        form = ttk.Frame(self, style="Card.TFrame", padding=24)
        form.grid(row=1, column=0, sticky="new", pady=(22, 0))
        form.columnconfigure(1, weight=1)

        ttk.Label(form, text="Cashier Name", style="PanelText.TLabel").grid(row=0, column=0, sticky="w", padx=(0, 12), pady=8)
        self.cashier_entry = ttk.Entry(form, textvariable=self.app.cashier_name)
        self.cashier_entry.grid(row=0, column=1, sticky="ew", pady=8)

        ttk.Label(form, text="Theme Label", style="PanelText.TLabel").grid(row=1, column=0, sticky="w", padx=(0, 12), pady=8)
        self.theme_combo = ttk.Combobox(
            form,
            textvariable=self.app.theme_label,
            values=tuple(THEME_PALETTES.keys()),
            state="readonly",
        )
        self.theme_combo.grid(row=1, column=1, sticky="ew", pady=8)

        self.status_label = ttk.Label(form, text="", style="PanelMuted.TLabel")
        self.status_label.grid(row=2, column=0, columnspan=2, sticky="w", pady=(10, 4))
        ttk.Button(form, text="Save Preferences", style="Accent.TButton", command=self.save).grid(row=3, column=1, sticky="w", pady=(12, 0))

    def save(self):
        if not self.app.cashier_name.get().strip():
            messagebox.showerror("Invalid Name", "Cashier name cannot be empty.")
            return
        self.app._configure_styles()
        self.status_label.configure(text="Preferences saved.")
        self.shell.update_header_info()


class AboutPage(Page):
    def __init__(self, parent, app, shell):
        super().__init__(parent, app, shell)
        self.add_page_title("About Page", "Application information.")

        about = ttk.Frame(self, style="Card.TFrame", padding=24)
        about.grid(row=1, column=0, sticky="new", pady=(22, 0))

        text = (
            "BR048 Coffee is a desktop coffee shop system built with Python tkinter and ttk.\n\n"
            "It includes login, dashboard navigation, menu browsing, order entry, cart management, "
            "checkout totals, customer records, inventory tracking, sales reports, and simple settings.\n\n"
            "Default login account for admin:\n"
            "Username: admin\n"
            "Password: admin123\n"
            "\n"
            "Default login account for user:\n"
            "Username: user\n"
            "Password: user123"
        )
        ttk.Label(about, text=text, style="PanelText.TLabel", justify="left", wraplength=760).grid(row=0, column=0, sticky="w")


if __name__ == "__main__":
    app = BR048CoffeeApp()
    app.mainloop()
