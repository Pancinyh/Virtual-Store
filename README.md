# Virtual Store

A simple inventory management system built with Python and Excel spreadsheets.

## Features

- Load products from an Excel file
- View all available products
- Filter products by category
- Purchase products and automatically update stock
- Save changes directly to the spreadsheet
- Validate spreadsheet structure and data types
- Handle invalid files and user input errors

## Technologies

- Python
- OpenPyXL
- Rich

## Installation

Clone the repository:

```bash
git clone https://github.com/Pancinyh/Virtual-Store
cd Virtual-Store
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the application:

```bash
python __main__.py
```

Place the Excel spreadsheet in the project directory and enter its name when prompted.

## Expected Spreadsheet Format

| ID | Name | Category | Price | Stock |
|----|------|----------|--------|--------|
| 1 | Mouse | Electronics | 99.90 | 15 |

### Data Requirements

- ID: Integer
- Name: Text
- Category: Text
- Price: Number
- Stock: Integer

## Concepts Practiced

- Object-Oriented Programming (OOP)
- Exception Handling
- File Manipulation
- Excel Automation with OpenPyXL
- Data Validation
- Lists and Sets

## Future Improvements

- Product registration
- Product removal
- Sales history
- Database integration
