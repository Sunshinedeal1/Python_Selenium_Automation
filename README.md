# Python Selenium Automation

This project covers Python-based UI automation using Selenium and CSV data comparison.

## 📁 Project Structure



Dwij_Automation_Assignment/
│
├── PartA/
│   ├── main.py
│   ├── common.py
│   ├── logindata.csv
│   ├── Screenshots/
│   └── README.md
│
├── PartB/
│   ├── main.py
│   ├── common.py
│   ├── expected.csv
│   ├── actual.csv
│   └── README.md
│
└── README.md



## Part 1: UI Automation (SauceDemo)

**Tools:** Python, Selenium WebDriver, CSV

- Data-driven login using `logindata.csv`.
- Sequential execution for multiple users.
- Error validation and failure screenshots.
- Product sorting (Price: Low to High) with dynamic price validation.
- Adds two random products and verifies the cart badge.
- Validates checkout item subtotal and final total.
- Handles slow-loading users using explicit waits.
- No `time.sleep()` or hard-coded product prices.

## Part 2: CSV Data Comparison

**Tools:** Python, CSV, Dictionary, Decimal

- Reads expected and actual CSV files.
- Detects duplicate keys.
- Identifies missing and unexpected records.
- Compares individual fields and reports mismatches.
- Supports case-insensitive text and numeric equivalence.

## Key Highlights

- Reusable Python functions.
- Data-driven testing.
- Explicit waits and exception handling.
- Dynamic validation and screenshot capture.
- CSV comparison and data normalization.
