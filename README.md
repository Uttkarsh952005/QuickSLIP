# QuickSLIP Billing Application

QuickSLIP is a modern, responsive, and easy-to-use billing application built using Python and `customtkinter`. It features a beautifully designed user interface ideal for fast food restaurants or cafes, allowing staff to quickly process orders, calculate totals, and generate/print receipts.

## Features

- **Modern UI**: Clean and aesthetically pleasing design with rounded corners and a customized dark purple color palette.
- **Menu Categories**: Dedicated sections for Burgers, Pizzas, and Shakes with easily adjustable quantities.
- **Dynamic Billing Area**: Generates a detailed, well-formatted receipt on the fly.
- **Print Functionality**: Allows saving the generated receipt directly as a `.txt` file for printing or record-keeping.
- **Form Validation**: Ensures essential customer details (Name and Mobile Number) are provided before generating a bill.

## Requirements

- Python 3.x
- `customtkinter`

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/yourusername/QuickSLIP.git
   cd QuickSLIP
   ```

2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the application from your terminal:

```bash
python main.py
```

1. Enter Customer Name, Mobile Number, and optionally Order Number.
2. Input the quantities for the desired menu items.
3. Click **TOTAL** to see a popup with the calculated total amount.
4. Click **BILL** to generate the receipt in the Billing Area.
5. Click **PRINT** to save the receipt as a text file in the same directory.
6. Click **CLEAR** to start a new order.

## Customization

You can easily adjust the prices and menu items by modifying the `self.burger_prices`, `self.pizza_prices`, and `self.shakes_prices` dictionaries in `main.py`.

## License

This project is open-source and available under the MIT License.
