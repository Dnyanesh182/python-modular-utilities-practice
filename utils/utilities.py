from datetime import datetime

def get_current_datetime():
    return datetime.now()

def format_datetime(dt):
    return dt.strftime("%Y-%m-%d %H:%M:%S")

def calculate_days_between(date1, date2):
    return abs((date2 - date1).days)