import pandas as pd

def create_dummy_date(data):
    base_date=pd.to_datetime(str(data['year'].iloc[0])+'-01-01')   # create first row date as '01-01-2025'
 
    # Dataset contains only 'transaction_time' and 'year' for time related analysis.
    # To support daily and weekly trend analysis, dummy sequential dates are created.
    # A new day is identified whenever transaction time resets after midnight.

    data['transaction_date']=(pd.to_datetime(base_date)+pd.to_timedelta(
        (data['transaction_time'] < data['transaction_time'].shift(1)).cumsum(),
        unit='D'
    )
    ).dt.date
    return data

def time_bucket(hour):
    if 6 <= hour <= 11:
        return "Morning"
    elif 12 <= hour <= 16:
        return "Afternoon"
    elif 17 <= hour <= 21:
        return "Evening"
    else:
        return "Late hours"
    
def add_features(data):
    data=create_dummy_date(data) # add dummy date column
    data['revenue'] = data['transaction_qty'] * data['unit_price']  #add revenue column
    data['hour'] = data['transaction_time'].apply(lambda t:t.hour) #add hour column
    data['day_of_week']=pd.to_datetime(data['transaction_date']).dt.day_name()    #add day of week(monday-sunday) column
    data['time_bucket'] = data['hour'].apply(time_bucket)   #add time buckets column
    data['month']=pd.to_datetime(data['transaction_date']).dt.month_name()
    return data