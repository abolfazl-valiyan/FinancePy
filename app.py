from flask import Flask, jsonify, render_template
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from openpyxl.styles.builtins import total

from modules.visualization import *
from  modules.analysis import *
app = Flask(__name__)
@app.route('/')
def home():
    data = load_data()

    income_data = data[data['type'] == 'income']
    expense_data = data[data['type'] == 'expense']

    category_expenses = expense_data.groupby('category')['amount'].sum()

    plot_income_expense_histogram(data)
    plot_category_expenses_bar(expense_data)
    plot_income_expense_line(income_data, expense_data)
    plot_income_expense_pie(income_data, expense_data)

    return render_template(
        'index.html',
        histogram_url='/static/income_expense_histogram.png',
        bar_url='/static/category_expenses_bar.png',
        line_url='/static/income_expense_line.png',
        pie_url='/static/income_expense_pie.png',
        category_expenses=category_expenses
    )
@app.route('/analysis')
def analysis():
    data = load_data()

    income, expense, savings = calculate_summary(data)
    category_expenses, expense_plot = analyze_expenses(data)
    forecasted_income, forecasted_expense, forecasted_savings = cash_flow_forecast(data)
    category_expenses, img_path = analyze_expenses(data)
    investments = {
        "Stock A": {"amount": 10000, "roi_percent": 5},
        "Stock B": {"amount": 15000, "roi_percent": 10},
        "Bond C": {"amount": 20000, "roi_percent": 3},
    }
    total_investment=investment_roi(investments)
    return render_template('analysis.html',
                           income=income,
                           expense=expense,
                           savings=savings,
                           category_expenses=category_expenses,
                           expense_plot=expense_plot,
                           forecasted_income=forecasted_income,
                           forecasted_expense=forecasted_expense,
                           forecasted_savings=forecasted_savings,
                           total_investment=total_investment)


if __name__ == '__main__':
    app.run(debug=True)
