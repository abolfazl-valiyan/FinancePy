import pandas as pd
import os


data_file = 'data/test.csv'



def check_data_file():
    if not os.path.exists(data_file):

        df = pd.DataFrame(columns=["type", "category", "amount"])
        df.to_csv(data_file, index=False)



def load_data():

    check_data_file()

    return pd.read_csv(data_file)


def save_data(data):
    data.to_csv(data_file, index=False)


def add_transaction(transaction_data):
    df = load_data()

    df = df.append(transaction_data, ignore_index=True)

    save_data(df)


def delete_transaction(index):
    df = load_data()

    df = df.drop(index)

    save_data(df)


def filter_by_type(transaction_type):
    df = load_data()

    return df[df['type'] == transaction_type]

