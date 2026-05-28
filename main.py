import pandas as pd
import streamlit as st
from src.analysis.time_of_day_demand import hourly_revenue_distribution, hourly_transaction_count, identify_evening_peaks, identify_midday_slow, identify_morning_rush
from src.analysis.day_of_week_performance import avg_revenue_by_day, avg_transaction_count, weekday_weekend_comparison
from src.analysis.sales_trend_analysis import daily_revenue_trend, store_level_trend, trend_direction, weekly_aggregation
from src.data_cleaning.data_cleaning import clean_data
from src.feature_engineering.feature_engineering import add_features

data_path='data/Afficionado-Coffee-Roasters.xlsx'
# -----get processed data function-----
@st.cache_data
def get_processed_data(path):

    try:
        datasets=pd.read_excel(path)     # load data
    except FileNotFoundError:
        raise FileNotFoundError(f"dataset not found with this path!")
    except Exception as e:
        raise Exception(f"Error loading dataset: {e}")
    
    data=datasets.copy()      # copy datasets
    data=clean_data(data)     # data cleaning
    data=add_features(data)     # add new features
    return data

# --------sales trend analysis------
@st.cache_data
def get_sales_trends(data):
    sales_trend_results={
        "daily_revenue_trends":daily_revenue_trend(data).reset_index(name='daily_revenue'),
        "weekly_revenue_and_transaction":weekly_aggregation(data).reset_index().rename(columns={'transaction_id':'transaction_count'}),
        "trend_direction":trend_direction(data).reset_index(name='trend_direction'),
        "store_level_trend":store_level_trend(data)
    }
    return sales_trend_results
# sales_trends = get_sales_trends(get_processed_data(data_path))
# print(sales_trends["daily_revenue_trends"])
# print(sales_trends)

# ---------day_of_week performance analysis-------
@st.cache_data
def get_day_of_week_analysis(data):
    day_of_week_results={
        "avg_revenue_by_day":avg_revenue_by_day(data).reset_index(name='avg_revenue'),
        "avg_transaction_count":avg_transaction_count(data).reset_index(name='avg_transaction'),
        "weekday_weekend_trend_compare":weekday_weekend_comparison(data).reset_index(name='weekdays vs weekend revenue')
    }
    return day_of_week_results

# -----time of day demand analysis------
@st.cache_data
def get_time_of_day_demand(data):
    time_of_day_demand_results={
        "hourly_transaction_count":hourly_transaction_count(data),
        "hourly_revenue_distribution":hourly_revenue_distribution(data),
        "morning_rush_hours":identify_morning_rush(data),
        "midday_slow_period":identify_midday_slow(data),
        "evening_peak_time":identify_evening_peaks(data)
    }
    return time_of_day_demand_results
# print(time_of_day_demand_rsults)

