import pandas as pd
# daily revenue trends
def daily_revenue_trend(data):
    data=data.copy()
    return data.groupby('transaction_date')['revenue'].sum()

# Weekly aggregation of revenue and transactions
def weekly_aggregation(data):
    data=data.copy()
    #create week column with format like w01,w02,..
    data['week']=pd.to_datetime(data['transaction_date']).dt.isocalendar().week
    #weekly aggregate
    weekly_data=data.groupby('week').agg({'revenue':'sum','transaction_id':'count'})
    return weekly_data

# Identification of upward/downward patterns
def trend_direction(data):
    # calculate day-to-day change
    trend=daily_revenue_trend(data).diff()
    # label direction
    trend_direction = trend.apply(
        lambda x: 'upward' if x > 0 else ('downward' if x < 0 else 'no change')
    )
    return trend_direction

# store level trend comparison
def store_level_trend(data):
    data=data.copy()
    return data.groupby(['transaction_date','store_location'])['revenue'].sum().unstack()  