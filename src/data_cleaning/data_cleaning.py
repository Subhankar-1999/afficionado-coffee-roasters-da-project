import pandas as pd

def clean_data(data):
    data=data.copy()
    # drop duplicates
    data = data.drop_duplicates()
     # drop rows where important fields are missing
    cols = ['transaction_id', 'transaction_time', 'transaction_qty', 'unit_price']
    data = data.dropna(subset=cols)

    # remove invalid values
    data = data[data['transaction_qty'] > 0]
    data = data[data['unit_price'] > 0]

    # ensure correct types
    data['transaction_qty'] = pd.to_numeric(data['transaction_qty'], errors='coerce')
    data['unit_price'] = pd.to_numeric(data['unit_price'], errors='coerce')

    return data