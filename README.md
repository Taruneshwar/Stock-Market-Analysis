# Intraday Trading Calculator

A simple Windows-friendly Python GUI for quick intraday stop loss and target calculations.

## Requirements
- Python 3.x
- Built-in `tkinter` module (included with standard Python installs on Windows)

## Run
1. Open a terminal in this folder.
2. Run `python intraday_calculator.py`

Or double-click `run_intraday_calculator.bat` on Windows.

> If Windows reports "Python was not found" even though Python is installed, disable the Python App Execution Alias in Settings > Apps > Advanced app settings > App execution aliases, or install Python from python.org.

## Usage
- Enter a limit price or current market price.
- Choose `Buy` or `Sell`.
- Click `Use reference` to populate the entry price from the selected price.
- Enter stop loss and target percentages.
- Enter quantity.
- Optionally enter a risk amount in rupees; if entered, the calculator will use that amount for possible loss and derive the stop price.
- Click `Calculate` to see stop price, stop loss %, target price, possible loss, possible gain, and risk/reward.
