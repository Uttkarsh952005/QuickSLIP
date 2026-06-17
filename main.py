import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox
import os
from datetime import datetime

# Initialize ctk
ctk.set_appearance_mode("Light")  

# Colors
BG_COLOR = "#c4bdf4"
FRAME_COLOR = "#503882"
TEXT_COLOR = "#ffffff"
ENTRY_BG = "#ffffff"
ENTRY_TEXT = "#000000"

class QuickSlipApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("QuickSLIP")
        self.geometry("1100x700")
        self.configure(fg_color=BG_COLOR)
        
        # Variables
        self.cust_name = tk.StringVar()
        self.mobile_num = tk.StringVar()
        self.order_num = tk.StringVar()
        
        # Prices
        self.burger_prices = {"Aloo Tikki Burger": 50, "KFC Burger": 120, "Crispy Corn Burger": 80, "Peri Peri Burger": 90, "Double Patty Burger": 150}
        self.pizza_prices = {"Margerita": 199, "Cheese Burst": 299, "Tanduri": 249, "Corn Capsium": 220, "Farmhouse": 350}
        self.shakes_prices = {"Chocolate": 100, "Strawberry": 110, "Kit Kat": 130, "Oreo": 120, "Butter Scotch": 110}
        
        self.burger_vars = {item: tk.StringVar() for item in self.burger_prices}
        self.pizza_vars = {item: tk.StringVar() for item in self.pizza_prices}
        self.shakes_vars = {item: tk.StringVar() for item in self.shakes_prices}
        
        self.total_cost = 0
        
        self.setup_ui()

    def setup_ui(self):
        # Font settings
        title_font = ctk.CTkFont(family="Arial", size=32, weight="bold")
        header_font = ctk.CTkFont(family="Arial", size=14, weight="bold")
        item_font = ctk.CTkFont(family="Arial", size=12, weight="bold")
        button_font = ctk.CTkFont(family="Arial", size=24, weight="bold")
        
        # Header
        header_frame = ctk.CTkFrame(self, fg_color=FRAME_COLOR, corner_radius=30, height=80)
        header_frame.pack(fill="x", padx=20, pady=(10, 5))
        header_frame.pack_propagate(False)
        header_label = ctk.CTkLabel(header_frame, text="🧾 QuickSLIP", font=title_font, text_color=TEXT_COLOR)
        header_label.pack(expand=True)
        
        # Customer Details
        cust_frame = ctk.CTkFrame(self, fg_color="transparent")
        cust_frame.pack(fill="x", padx=20, pady=5)
        
        def create_cust_entry(parent, text, var):
            frame = ctk.CTkFrame(parent, fg_color=FRAME_COLOR, corner_radius=20, height=50)
            frame.pack(side="left", expand=True, fill="both", padx=5)
            frame.pack_propagate(False)
            lbl = ctk.CTkLabel(frame, text=text, font=header_font, text_color=TEXT_COLOR)
            lbl.pack(side="left", padx=(15, 5))
            entry = ctk.CTkEntry(frame, textvariable=var, fg_color=ENTRY_BG, text_color=ENTRY_TEXT, corner_radius=15, height=30, border_width=0)
            entry.pack(side="right", padx=(5, 15), fill="x", expand=True)
            return frame

        create_cust_entry(cust_frame, "👤 CUSTOMER NAME :", self.cust_name)
        create_cust_entry(cust_frame, "📱 MOBILE NUMBER :", self.mobile_num)
        create_cust_entry(cust_frame, "🛒 ORDER NUMBER :", self.order_num)
        
        # Main Content Area
        main_frame = ctk.CTkFrame(self, fg_color="transparent")
        main_frame.pack(fill="both", expand=True, padx=20, pady=5)
        
        # Menu Section
        menu_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        menu_frame.pack(side="left", fill="both", expand=True)
        
        def create_menu_column(parent, title, icon, items_dict, vars_dict):
            col_frame = ctk.CTkFrame(parent, fg_color=FRAME_COLOR, corner_radius=20)
            col_frame.pack(side="left", fill="both", expand=True, padx=5)
            
            header = ctk.CTkLabel(col_frame, text=f"{icon}    {title}    {icon}", font=header_font, text_color=TEXT_COLOR)
            header.pack(pady=(15, 10))
            
            sep = ctk.CTkFrame(col_frame, height=2, fg_color="#7b62b5")
            sep.pack(fill="x", padx=10, pady=(0, 10))
            
            for item in items_dict:
                item_lbl = ctk.CTkLabel(col_frame, text=item.upper(), font=item_font, text_color=TEXT_COLOR)
                item_lbl.pack(anchor="center", pady=(5, 0))
                
                entry = ctk.CTkEntry(col_frame, textvariable=vars_dict[item], fg_color=ENTRY_BG, text_color=ENTRY_TEXT, corner_radius=15, height=25, border_width=0, justify="center")
                entry.pack(padx=20, pady=(2, 10), fill="x")

        create_menu_column(menu_frame, "BURGER", "🍔", self.burger_prices, self.burger_vars)
        create_menu_column(menu_frame, "PIZZA", "🍕", self.pizza_prices, self.pizza_vars)
        create_menu_column(menu_frame, "SHAKES", "🥤", self.shakes_prices, self.shakes_vars)
        
        # Billing Area Section
        billing_frame = ctk.CTkFrame(main_frame, fg_color=FRAME_COLOR, corner_radius=20, width=320)
        billing_frame.pack(side="right", fill="both", padx=(5, 0))
        billing_frame.pack_propagate(False)
        
        bill_header = ctk.CTkLabel(billing_frame, text="🧾    BILLING AREA    🧾", font=header_font, text_color=TEXT_COLOR)
        bill_header.pack(pady=(15, 10))
        
        self.bill_text = ctk.CTkTextbox(billing_frame, fg_color="#e0e0e0", text_color="#000000", corner_radius=15, font=ctk.CTkFont(family="Courier", size=14))
        self.bill_text.pack(fill="both", expand=True, padx=15, pady=(0, 15))
        
        # Action Buttons Section
        btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        btn_frame.pack(fill="x", padx=20, pady=(5, 15))
        
        btn_total = ctk.CTkButton(btn_frame, text="TOTAL", font=button_font, fg_color=FRAME_COLOR, hover_color="#3c2a63", corner_radius=25, height=60, command=self.calculate_total)
        btn_total.pack(side="left", expand=True, fill="both", padx=5)
        
        btn_bill = ctk.CTkButton(btn_frame, text="BILL", font=button_font, fg_color=FRAME_COLOR, hover_color="#3c2a63", corner_radius=25, height=60, command=self.generate_bill)
        btn_bill.pack(side="left", expand=True, fill="both", padx=5)
        
        btn_clear = ctk.CTkButton(btn_frame, text="CLEAR", font=button_font, fg_color=FRAME_COLOR, hover_color="#3c2a63", corner_radius=25, height=60, command=self.clear_fields)
        btn_clear.pack(side="left", expand=True, fill="both", padx=5)
        
        btn_print = ctk.CTkButton(btn_frame, text="PRINT", font=button_font, fg_color=FRAME_COLOR, hover_color="#3c2a63", corner_radius=25, height=60, command=self.print_bill)
        btn_print.pack(side="left", expand=True, fill="both", padx=5)
        
    def _get_qty(self, var):
        val = var.get().strip()
        if not val:
            return 0
        try:
            return int(val)
        except ValueError:
            return 0

    def calculate_total(self):
        self.total_cost = 0
        
        for item, price in self.burger_prices.items():
            self.total_cost += self._get_qty(self.burger_vars[item]) * price
            
        for item, price in self.pizza_prices.items():
            self.total_cost += self._get_qty(self.pizza_vars[item]) * price
            
        for item, price in self.shakes_prices.items():
            self.total_cost += self._get_qty(self.shakes_vars[item]) * price
            
        messagebox.showinfo("Total", f"Total Amount: ₹{self.total_cost}")
        
    def generate_bill(self):
        if not self.cust_name.get() or not self.mobile_num.get():
            messagebox.showwarning("Incomplete Details", "Please enter customer name and mobile number.")
            return
            
        self.bill_text.delete("1.0", "end")
        
        # Header
        bill = f"{'='*35}\n"
        bill += f"{'QuickSLIP Billing':^35}\n"
        bill += f"{'='*35}\n"
        bill += f"Date: {datetime.now().strftime('%d/%m/%Y %H:%M')}\n"
        bill += f"Name: {self.cust_name.get()}\n"
        bill += f"Mobile: {self.mobile_num.get()}\n"
        bill += f"Order No: {self.order_num.get()}\n"
        bill += f"{'-'*35}\n"
        bill += f"{'Item':<15} {'Qty':<5} {'Total':>10}\n"
        bill += f"{'-'*35}\n"
        
        total_amt = 0
        
        # Items
        def add_items_to_bill(prices_dict, vars_dict):
            nonlocal bill, total_amt
            for item, price in prices_dict.items():
                qty = self._get_qty(vars_dict[item])
                if qty > 0:
                    subtotal = qty * price
                    total_amt += subtotal
                    name = item[:14]
                    bill += f"{name:<15} {qty:<5} {subtotal:>10}\n"
                    
        add_items_to_bill(self.burger_prices, self.burger_vars)
        add_items_to_bill(self.pizza_prices, self.pizza_vars)
        add_items_to_bill(self.shakes_prices, self.shakes_vars)
        
        bill += f"{'-'*35}\n"
        bill += f"{'Grand Total:':<20} {total_amt:>10}\n"
        bill += f"{'='*35}\n"
        bill += f"{'Thank You! Visit Again':^35}\n"
        
        self.bill_text.insert("1.0", bill)
        self.total_cost = total_amt

    def clear_fields(self):
        self.cust_name.set("")
        self.mobile_num.set("")
        self.order_num.set("")
        
        for var in self.burger_vars.values():
            var.set("")
        for var in self.pizza_vars.values():
            var.set("")
        for var in self.shakes_vars.values():
            var.set("")
            
        self.bill_text.delete("1.0", "end")
        self.total_cost = 0

    def print_bill(self):
        content = self.bill_text.get("1.0", "end-1c")
        if not content.strip():
            messagebox.showwarning("Empty Bill", "Please generate a bill first.")
            return
            
        try:
            filename = f"bill_{self.order_num.get() if self.order_num.get() else 'unknown'}.txt"
            with open(filename, "w", encoding="utf-8") as f:
                f.write(content)
            messagebox.showinfo("Print Success", f"Bill has been saved to {filename}")
        except Exception as e:
            messagebox.showerror("Print Error", f"Failed to print bill: {str(e)}")

if __name__ == "__main__":
    app = QuickSlipApp()
    app.mainloop()
