import tkinter as tk
from tkinter import ttk


class IntradayCalculator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Intraday Trading Calculator")
        self.geometry("640x520")
        self.minsize(560, 420)
        self.resizable(True, True)

        self.trade_type = tk.StringVar(value="Buy")
        self.reference_type = tk.StringVar(value="limit")
        self.limit_price = tk.StringVar(value="0")
        self.market_price = tk.StringVar(value="0")
        self.entry_price = tk.StringVar(value="0")
        self.stop_pct = tk.StringVar(value="1")
        self.target_pct = tk.StringVar(value="2")
        self.quantity = tk.StringVar(value="1")
        self.risk_amount = tk.StringVar(value="0")

        self.stop_price = tk.StringVar(value="0")
        self.actual_stop_pct = tk.StringVar(value="0")
        self.target_price = tk.StringVar(value="0")
        self.total_invested = tk.StringVar(value="0")
        self.risk_amount_used = tk.StringVar(value="0")
        self.loss_amount = tk.StringVar(value="0")
        self.gain_amount = tk.StringVar(value="0")
        self.risk_reward = tk.StringVar(value="0")

        self.create_widgets()

    def create_widgets(self):
        heading = ttk.Label(self, text="Intraday Trading Calculator", font=("Segoe UI", 16, "bold"))
        heading.pack(pady=10)

        frame = ttk.Frame(self)
        frame.pack(padx=16, pady=4, fill="x")

        # Trade type
        ttk.Label(frame, text="Trade type:").grid(row=0, column=0, sticky="w", pady=4)
        ttk.Radiobutton(frame, text="Buy", variable=self.trade_type, value="Buy").grid(row=0, column=1, sticky="w")
        ttk.Radiobutton(frame, text="Sell", variable=self.trade_type, value="Sell").grid(row=0, column=2, sticky="w")

        # Reference price selection
        ttk.Label(frame, text="Reference price:").grid(row=1, column=0, sticky="w", pady=4)
        ttk.Radiobutton(frame, text="Limit price", variable=self.reference_type, value="limit").grid(row=1, column=1, sticky="w")
        ttk.Radiobutton(frame, text="Current market", variable=self.reference_type, value="market").grid(row=1, column=2, sticky="w")

        # Prices and quantities
        ttk.Label(frame, text="Limit price:").grid(row=2, column=0, sticky="w", pady=4)
        ttk.Entry(frame, textvariable=self.limit_price, width=14).grid(row=2, column=1, sticky="w")

        ttk.Label(frame, text="Current market price:").grid(row=3, column=0, sticky="w", pady=4)
        ttk.Entry(frame, textvariable=self.market_price, width=14).grid(row=3, column=1, sticky="w")

        ttk.Label(frame, text="Entry price:").grid(row=4, column=0, sticky="w", pady=4)
        entry_price_widget = ttk.Entry(frame, textvariable=self.entry_price, width=14)
        entry_price_widget.grid(row=4, column=1, sticky="w")
        ttk.Button(frame, text="Use reference", command=self.use_reference_price).grid(row=4, column=2, padx=6)

        ttk.Label(frame, text="Stop loss %:").grid(row=5, column=0, sticky="w", pady=4)
        ttk.Entry(frame, textvariable=self.stop_pct, width=14).grid(row=5, column=1, sticky="w")

        ttk.Label(frame, text="Target %:").grid(row=6, column=0, sticky="w", pady=4)
        ttk.Entry(frame, textvariable=self.target_pct, width=14).grid(row=6, column=1, sticky="w")

        ttk.Label(frame, text="Quantity:").grid(row=7, column=0, sticky="w", pady=4)
        ttk.Entry(frame, textvariable=self.quantity, width=14).grid(row=7, column=1, sticky="w")

        ttk.Label(frame, text="Risk amount (₹):").grid(row=8, column=0, sticky="w", pady=4)
        ttk.Entry(frame, textvariable=self.risk_amount, width=14).grid(row=8, column=1, sticky="w")

        # Buttons
        button_frame = ttk.Frame(self)
        button_frame.pack(pady=10)
        ttk.Button(button_frame, text="Calculate", command=self.calculate).grid(row=0, column=0, padx=6)
        ttk.Button(button_frame, text="Reset", command=self.reset_all).grid(row=0, column=1, padx=6)

        # Results (scrollable)
        result_container = ttk.LabelFrame(self, text="Results", padding=(6, 6))
        result_container.pack(padx=12, pady=10, fill="both", expand=True)

        canvas = tk.Canvas(result_container, borderwidth=0, highlightthickness=0)
        vsb = ttk.Scrollbar(result_container, orient="vertical", command=canvas.yview)
        canvas.configure(yscrollcommand=vsb.set)
        vsb.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)

        result_frame = ttk.Frame(canvas)
        canvas.create_window((0, 0), window=result_frame, anchor="nw")

        # Populate rows inside the scrollable frame
        self.add_result_row(result_frame, "Stop loss price:", self.stop_price, 0)
        self.add_result_row(result_frame, "Stop loss %:", self.actual_stop_pct, 1)
        self.add_result_row(result_frame, "Target price:", self.target_price, 2)
        self.add_result_row(result_frame, "Total invested:", self.total_invested, 3)
        self.add_result_row(result_frame, "Risk amount used:", self.risk_amount_used, 4)
        self.add_result_row(result_frame, "Loss if stop reached:", self.loss_amount, 5)
        self.add_result_row(result_frame, "Profit if target reached:", self.gain_amount, 6)
        self.add_result_row(result_frame, "Risk / Reward:", self.risk_reward, 7)

        def _on_frame_configure(event):
            canvas.configure(scrollregion=canvas.bbox("all"))

        result_frame.bind("<Configure>", _on_frame_configure)

        # Enable mousewheel scrolling on Windows
        def _on_mousewheel(event):
            canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

        canvas.bind_all("<MouseWheel>", _on_mousewheel)

        note = ttk.Label(self, text="If Risk amount is entered, the stop price is calculated from that fixed risk.")
        note.pack(pady=4)

    def add_result_row(self, parent, label_text, text_var, row):
        ttk.Label(parent, text=label_text).grid(row=row, column=0, sticky="w", pady=4)
        ttk.Label(parent, textvariable=text_var).grid(row=row, column=1, sticky="e", pady=4)

    def use_reference_price(self):
        try:
            if self.reference_type.get() == "limit":
                price = float(self.limit_price.get())
            else:
                price = float(self.market_price.get())
            self.entry_price.set(f"{price:.2f}")
        except ValueError:
            self.entry_price.set("0")

    def calculate(self):
        try:
            entry = float(self.entry_price.get())
            stop_pct = float(self.stop_pct.get())
            target_pct = float(self.target_pct.get())
            quantity = float(self.quantity.get())
            risk_amount = float(self.risk_amount.get())
            if quantity <= 0:
                quantity = 1
            if risk_amount < 0:
                risk_amount = 0

            direction = self.trade_type.get()
            target_price = entry * (1 + target_pct / 100) if direction == "Buy" else entry * (1 - target_pct / 100)

            if risk_amount > 0:
                if direction == "Buy":
                    stop_price = entry - (risk_amount / quantity)
                else:
                    stop_price = entry + (risk_amount / quantity)
                loss = risk_amount
            else:
                if direction == "Buy":
                    stop_price = entry * (1 - stop_pct / 100)
                else:
                    stop_price = entry * (1 + stop_pct / 100)
                loss = max(0.0, abs(entry - stop_price) * quantity)

            if direction == "Buy":
                gain = max(0.0, (target_price - entry) * quantity)
            else:
                gain = max(0.0, (entry - target_price) * quantity)

            actual_stop_pct = abs(entry - stop_price) / entry * 100 if entry != 0 else 0
            reward = gain / loss if loss > 0 else float('inf')

            total_invested = entry * quantity

            self.stop_price.set(f"{stop_price:.2f}")
            self.actual_stop_pct.set(f"{actual_stop_pct:.2f}%")
            self.target_price.set(f"{target_price:.2f}")
            self.total_invested.set(f"₹{total_invested:,.2f}")
            self.risk_amount_used.set(f"₹{risk_amount:,.2f}")
            self.loss_amount.set(f"₹{loss:,.2f}")
            self.gain_amount.set(f"₹{gain:,.2f}")
            self.risk_reward.set("∞" if reward == float('inf') else f"{reward:.2f}")

        except ValueError:
            self.stop_price.set("0")
            self.actual_stop_pct.set("0")
            self.target_price.set("0")
            self.loss_amount.set("₹0.00")
            self.gain_amount.set("₹0.00")
            self.risk_reward.set("0")

    def reset_all(self):
        self.limit_price.set("0")
        self.market_price.set("0")
        self.entry_price.set("0")
        self.stop_pct.set("1")
        self.target_pct.set("2")
        self.quantity.set("1")
        self.risk_amount.set("0")
        self.stop_price.set("0")
        self.actual_stop_pct.set("0")
        self.target_price.set("0")
        self.total_invested.set("0")
        self.risk_amount_used.set("0")
        self.loss_amount.set("0")
        self.gain_amount.set("0")
        self.risk_reward.set("0")


if __name__ == "__main__":
    app = IntradayCalculator()
    app.mainloop()
