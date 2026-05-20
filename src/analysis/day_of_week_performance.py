# Average revenue by day of week
def avg_revenue_by_day(data):
    return data.groupby('day_of_week')['revenue'].mean()

# Average transaction count by day
def avg_transaction_count(data):
    # daily transaction count
    daily_transactions=data.groupby(['transaction_date','day_of_week'])['transaction_id'].count()
    # avg transaction by day
    avg_transactions=daily_transactions.groupby(['day_of_week']).mean()
    return avg_transactions

# Weekday vs weekend comparison
def weekday_weekend_comparison(data):
    data=data.copy()
    # create week_type
    data['week_type']=data['day_of_week'].apply(lambda x: 'weekend' if x in['Saturday','Sunday'] else 'weekday')
    return data.groupby('week_type')['revenue'].mean()
