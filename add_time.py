def add_time(start, duration, day_of_week=None):
    # Split the start time into components
    start_time, period = start.split()  # e.g., "3:00 PM" -> "3:00", "PM"   
    period = period.strip().upper()  # Normalize period to uppercase
    start_hour, start_minutes = map(int, start_time.split(':'))  # e.g., "3:00" -> 3, 0
    duration_hour, duration_minutes = map(int, duration.split(':'))  # e.g., "2:30" -> 2, 30

    # Convert 12-hour format to 24-hour format for easier calculations
    time_format = (start_hour % 12) + (12 if period == "PM" else 0)

    # Convert time to minutes
    total_minutes = time_format * 60 + start_minutes + duration_hour * 60 + duration_minutes

    # Days later
    days_later = total_minutes // 1440 

    new_hour = (total_minutes // 60) % 24 # Diveds minutes by 60 to get hours, then mod 24 to wrap around after 24 hours
    new_minutes = total_minutes % 60 # Gets the remaining minutes after converting to hours

    # Convert back to 12-hour format
    new_period = "AM" if new_hour < 12 else "PM"
    new_hour = new_hour % 12 or 12 # Convert back to 12-hour format

    if days_later == 0:
        number_of_days = ""
    elif days_later == 1:
        number_of_days = " (next day)"
    else:
        number_of_days = f" ({days_later} days later)"
    
    if day_of_week:
        days_of_week = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        day_index = days_of_week.index(day_of_week.capitalize())
        new_day_index = (day_index + days_later) % 7
        day_of_week = f", {days_of_week[new_day_index]}"
    else:
        day_of_week = ""

    
    new_time = f"{new_hour}:{new_minutes:02d} {new_period}{day_of_week}{number_of_days}"


    return new_time