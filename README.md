# 💰 FinancePy Dashboard

[![Flask Version](https://img.shields.io/badge/Flask-3.1.0-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![Python Version](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![pandas](https://img.shields.io/badge/pandas-2.2.2-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![NumPy](https://img.shields.io/badge/NumPy-2.4.6-013243?style=for-the-badge&logo=numpy&logoColor=white)](https://numpy.org/)

A lightweight personal finance **Dashboard** for visualizing income, expenses, and savings. Built using **Flask 3.x**, **pandas**, **NumPy**, **matplotlib**, and **seaborn**, this system loads transactional records from a CSV dataset, computes income/expense summaries, generates income-versus-expense charts, and forecasts cash flow on a 12-month horizon.

Designed with a clean separation of concerns, each subsystem (data persistence, financial analysis, and chart generation) is encapsulated as a standalone Python module, keeping the application simple and easy to extend.

---

## 🗺️ System Architecture & Domain Modeling

This project follows a straightforward request-driven flow. Flask routes load the CSV dataset, delegate computation to the analysis and visualization modules, and finally render Jinja2 templates with the computed values and the generated chart images:

```mermaid
flowchart LR
    USER --> DASH["GET / (Dashboard)"]
    USER --> AN["GET /analysis"]

    DASH --> CSV[(data/test.csv)]
    AN --> CSV

    DASH --> VIZ["modules/visualization.py"]
    CSV --> VIZ
    VIZ --> PNG["static/ *.png charts"]

    AN --> ANA["modules/analysis.py"]
    CSV --> ANA

    PNG --> T1["templates/index.html"]
    ANA --> T2["templates/analysis.html"]
```

---

## 🚀 Key Modules & Capabilities

### ⚙️ 1. Web Application Layer (`app.py`)
* **Home Dashboard (`/`)**: Loads the transactional dataset, splits records into income and expense streams, aggregates expenses by category, and renders a dashboard with four generated charts (histogram, category bar, income/expense line, income/expense pie) plus a category expenses summary.
* **Financial Analysis (`/analysis`)**: Computes total income, total expense, and net savings, analyzes expenses by category, forecasts the next 12 months of cash flow, and evaluates the total ROI of a sample investment portfolio.

### 🗄️ 2. Data Management (`modules/data_manager.py`)
* **CSV Persistence**: Backed by `data/test.csv` with the columns `type`, `category`, `amount`, and `date`.
* **Safe Loading**: Automatically creates an empty dataset with the expected columns when the file is missing.
* **Transaction Operations**: Helpers to save the dataset, append new transactions, delete transactions by index, and filter records by transaction type (`income` / `expense`).

### 📊 3. Financial Analysis (`modules/analysis.py`)
* **Summary Calculations**: Total income, total expense, and savings (`income - expense`) computed across the dataset.
* **Expense Categorization**: Per-category expense totals sorted in descending order, exported as a bar chart (`static/category_expenses.png`).
* **Cash Flow Forecasting**: 12-month forecast of income, expense, and savings derived from monthly averages.
* **Investment ROI**: Total return-on-investment computed for a sample portfolio of stocks and bonds.

### 📈 4. Visualization Engine (`modules/visualization.py`)
* **Histogram**: Income and expense distribution with kernel density estimation (`static/income_expense_histogram.png`).
* **Bar Chart**: Total expenses grouped by category (`static/category_expenses_bar.png`).
* **Line Chart**: Income and expenses over time from the date column (`static/income_expense_line.png`).
* **Pie Chart**: Income vs. expense share of the total (`static/income_expense_pie.png`).

---

## 🛠️ Tech Stack & Dependencies

* **Core Engine**: Python `3.12` & Flask `3.1.0`
* **Data & Math**: pandas (`2.2.2`) & NumPy (`2.4.6`)
* **Visualization**: matplotlib (`3.9.1`) & seaborn (`0.13.2`)
* **Templating**: Jinja2, bundled with Flask
* **Spreadsheet Integration**: openpyxl (`3.1.5`)
* **Storage**: Local CSV dataset (`data/test.csv`) for development and production alike

---

## 📂 Project Structure

```text
FinancePy/
├── app.py                       # Flask entry point, routes & dashboard wiring
├── modules/
│   ├── analysis.py              # Summaries, expense analysis, forecasting & ROI
│   ├── data_manager.py          # CSV load, save, add, delete & filter helpers
│   └── visualization.py         # Chart generation (histogram, bar, line, pie)
├── data/
│   └── test.csv                 # Sample transactional dataset
├── static/
│   ├── css/style.css            # Dashboard stylesheet
│   └── *.png                    # Generated chart images (histogram, bar, line, pie)
├── templates/
│   ├── index.html               # Dashboard view with summary & charts
│   └── analysis.html            # Financial analysis view (forecast & ROI)
└── .gitignore                   # Ignored environment & cache files
```

---

## ⚡ Getting Started

### Option A: Local Setup (Native Python)

1. **Clone the repository and enter the directory**:
   ```bash
   cd FinancePy
   ```

2. **Create and activate a virtual environment**:
   ```bash
   python -m venv venv
   # On Windows:
   .\venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**:
   ```bash
   python app.py
   ```
   *Access the Dashboard at [http://127.0.0.1:5000/](http://127.0.0.1:5000/) and the Financial Analysis page at [http://127.0.0.1:5000/analysis](http://127.0.0.1:5000/analysis)*

The application runs on Flask's built-in development server with `debug=True`, regenerating its chart images under `static/` on every request.

---

## 📡 Routes & Dashboard Walkthrough

With the server running, navigate to `http://127.0.0.1:5000/` to launch the **Dashboard**.

### 1. Home Dashboard (`/`)

The landing page loads the dataset, filters income and expense records, and aggregates expenses by category. Four charts are generated and rendered alongside the category expenses summary:

* **Income & Expense Histogram** — distribution of amounts by type.
* **Category Expense Bar Chart** — total expenses per category.
* **Income vs Expense Line Chart** — transaction amounts over time.
* **Income vs Expense Pie Chart** — overall income/expense share.

A *"see-analysis"* link at the bottom of the chart grid points to the analysis page.

### 2. Financial Analysis (`/analysis`)

The analysis page renders the computed financial insights:

```text
Total Income            → sum of income records
Total Expense           → sum of expense records
Savings                 → income minus expense
Category Expenses       → per-category expense totals (descending)
Forecasted Income       → average monthly income × 12
Forecasted Expense      → average monthly expense × 12
Forecasted Savings      → forecasted income minus forecasted expense
Total Investment ROI    → summed ROI of the sample portfolio
```

---

## 🧪 Localization & Time

* **Date Format**: Transactional records in the sample dataset store dates in `M/D/YYYY` format (e.g. `1/1/2025`).
* **Localization**: The bundled stylesheet includes Persian (Farsi) comment annotations for the link styling rules.

---

## 📝 License

No LICENSE file is currently present in the repository; licensing terms have not yet been specified.