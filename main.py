from utils.utilities import get_current_datetime, format_datetime, calculate_days_between
from datetime import datetime

current_time = get_current_datetime()

print("Current Date and Time:", current_time)
print("Formatted DateTime:", format_datetime(current_time))

date1 = datetime(2024, 1, 1)
date2 = datetime(2024, 12, 31)

print("Days Between:", calculate_days_between(date1, date2))