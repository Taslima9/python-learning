from datetime import date, timedelta

def date_range(start_date, end_date, interval_days):
        current_date = start_date

        while current_date <= end_date:
            yield current_date
            current_date += timedelta(days=interval_days)

start = date(2025, 1, 1)
end = date(2025, 1, 5)

for day in date_range(start, end, 1):
    print(day.strftime("%Y-%m-%d"))