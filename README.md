# BR048 Coffee

BR048 Coffee is a desktop coffee shop management system built with Python's built-in `tkinter` and `ttk` libraries.

## Features

- Login for admin and customer accounts
- Dashboard overview for shop activity
- Menu browsing and order entry
- Cart management with item removal and clearing
- Checkout with subtotal, tax, total, and payment method
- Customer record management
- Inventory tracking and restocking
- Sales reports
- Theme and cashier name settings

## Requirements

- Python 3.x
- Tkinter support, which is included with most standard Python installations

No third-party packages are required.

## How to Run

From the project folder, run:

```bash
python ttk/br.py
```

On Windows PowerShell, you can also run:

```powershell
python .\ttk\br.py
```

## Default Accounts

| Role | Username | Password |
| --- | --- | --- |
| Admin | `admin` | `admin123` |
| Customer | `user` | `user123` |

## Project Structure

```text
.
├── README.md
└── ttk/
    └── br.py
```

## Notes

The application stores menu items, customers, inventory, cart items, and sample sales data in memory while it is running. Data resets when the app is closed.
