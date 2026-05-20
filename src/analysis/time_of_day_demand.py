# Hourly transactions
def hourly_transaction_count(data):
    return data.groupby(['hour','time_bucket'])['transaction_id'].count()

# Hourly revenue distribution
def hourly_revenue_distribution(data):
    return  data.groupby('hour')['revenue'].sum()

# Morning rush hours
def identify_morning_rush(data):
    hourly=hourly_transaction_count(data)
    # filter morning hours (6–11)
    morning = hourly[hourly.index.get_level_values('time_bucket') == 'Morning']
    morning=morning.reset_index().rename(columns={'transaction_id':'transaction_count'})
    # average transaction count
    avg_transaction_count=morning['transaction_count'].mean()
    rush_hours = morning[morning['transaction_count'] > avg_transaction_count]
    return rush_hours['hour'].tolist()

# Midday slow periods
def identify_midday_slow(data):
    hourly = hourly_transaction_count(data)
    # filter midday hours (12–16)
    midday = hourly[hourly.index.get_level_values('time_bucket')=='Afternoon']
    midday=midday.reset_index().rename(columns={'transaction_id':'transaction_count'})
    avg_transaction_count = midday['transaction_count'].mean()
    slow_hours = midday[midday['transaction_count'] < avg_transaction_count]
    return slow_hours['hour'].tolist()

# Evening peaks
def identify_evening_peaks(data):
    hourly = hourly_transaction_count(data)
    # filter evening hours (17–21)
    evening = hourly[hourly.index.get_level_values('time_bucket')=='Evening']
    evening=evening.reset_index().rename(columns={'transaction_id':'transaction_count'})
    avg_transaction_count = evening['transaction_count'].mean()
    peak_hours = evening[evening['transaction_count'] > avg_transaction_count]
    return peak_hours['hour'].tolist()

