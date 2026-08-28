import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def load_data():
    return pd.read_csv("data/test.csv")


def plot_income_expense_trend(data):
    income_data = data[data['type'] == 'income']
    expense_data = data[data['type'] == 'expense']

    income_data['date'] = pd.to_datetime(income_data['date'])
    expense_data['date'] = pd.to_datetime(expense_data['date'])

    plt.figure(figsize=(12, 6))
    plt.plot(income_data['date'], income_data['amount'], label='Income', color='green')
    plt.plot(expense_data['date'], expense_data['amount'], label='Expense', color='red')

    plt.title('Income and Expense Trend')
    plt.xlabel('Date')
    plt.ylabel('Amount')
    plt.legend()
    plt.xticks(rotation=45)
    plt.grid(True)
    plt.show()


def plot_expense_distribution(data):
    expenses = data[data['type'] == 'expense']

    category_expenses = expenses.groupby('category')['amount'].sum()

    plt.figure(figsize=(8, 8))
    category_expenses.plot.pie(autopct='%1.1f%%', startangle=90,
                               colors=sns.color_palette('Set3', len(category_expenses)))
    plt.title('Expense Distribution by Category')
    plt.ylabel('')
    plt.show()


def plot_income_vs_expense(data):
    income = data[data['type'] == 'income']['amount'].sum()
    expense = data[data['type'] == 'expense']['amount'].sum()

    plt.figure(figsize=(8, 6))
    plt.bar(['Income', 'Expense'], [income, expense], color=['green', 'red'])
    plt.title('Total Income vs Total Expense')
    plt.ylabel('Amount')
    plt.show()


def plot_income_expense_histogram(data):
    plt.figure(figsize=(10, 7.5))

    sns.histplot(data=data, x='amount', hue='type', bins=30, kde=True,
                 palette={'income': 'green', 'expense': 'red'})

    plt.title('Income and Expense Distribution')
    plt.xlabel('Amount')
    plt.ylabel('Frequency')

    plt.savefig('static/income_expense_histogram.png')
    plt.close()


def plot_category_expenses_bar(expense_data):
    category_expenses = expense_data.groupby('category')['amount'].sum().sort_values(ascending=False)

    sns.barplot(x=category_expenses.index, y=category_expenses.values, palette='Blues_d')
    plt.xlabel('Category')
    plt.ylabel('Total Expenses')
    plt.title('Total Expenses by Category')

    plt.savefig('static/category_expenses_bar.png')
    plt.close()


def plot_income_expense_line(income_data, expense_data):
    income_data['date'] = pd.to_datetime(income_data['date'])
    expense_data['date'] = pd.to_datetime(expense_data['date'])

    plt.plot(income_data['date'], income_data['amount'], label='Income', color='green')
    plt.plot(expense_data['date'], expense_data['amount'], label='Expense', color='red')
    plt.xlabel('Date')
    plt.ylabel('Amount')
    plt.title('Income and Expenses over Time')

    plt.legend()

    plt.savefig('static/income_expense_line.png')
    plt.close()


def plot_income_expense_pie(income_data, expense_data):
    total_income = income_data['amount'].sum()
    total_expense = expense_data['amount'].sum()

    labels = ['Income', 'Expense']
    values = [total_income, total_expense]
    colors = ['#4CAF50', '#F44336']

    plt.pie(values, labels=labels, colors=colors, autopct='%1.1f%%', startangle=90, shadow=True)
    plt.title('Income vs Expense Distribution')

    plt.savefig('static/income_expense_pie.png')
    plt.close()
