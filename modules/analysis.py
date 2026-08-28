import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import io
import os

import base64
def load_data():
    return pd.read_csv("data/test.csv")


def calculate_summary(data):
    income = np.sum(data[data['type'] == 'income']['amount'])
    expense = np.sum(data[data['type'] == 'expense']['amount'])
    savings = income - expense
    return income, expense, savings






def analyze_expenses(data):
    expenses = data[data['type'] == 'expense']

    category_expenses = expenses.groupby('category')['amount'].sum().sort_values(ascending=False)

    plt.figure(figsize=(10, 6))
    sns.barplot(x=category_expenses.index, y=category_expenses.values, palette='Blues_d', hue=category_expenses.index)
    plt.title('Distribution of Expenses by Category')
    plt.xlabel('Expense Category')
    plt.ylabel('Total Amount')
    plt.xticks(rotation=45)

    img_path = os.path.join('static', 'category_expenses.png')
    plt.savefig(img_path, format='png')
    plt.close()

    return category_expenses, img_path



def cash_flow_forecast(data, months=12):
    avg_income = np.mean(data[data['type'] == 'income']['amount'])
    avg_expense = np.mean(data[data['type'] == 'expense']['amount'])

    forecasted_income = avg_income * months
    forecasted_expense = avg_expense * months
    forecasted_savings = forecasted_income - forecasted_expense

    return forecasted_income, forecasted_expense, forecasted_savings


def investment_roi(investments):
    roi_values = []
    for investment, details in investments.items():
        amount = details["amount"]
        roi_percent = details["roi_percent"]
        roi_value = amount * (roi_percent / 100)
        roi_values.append(roi_value)

    total_roi = sum(roi_values)
    return total_roi