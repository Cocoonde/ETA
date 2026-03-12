import sys
from datetime import datetime, timedelta


def main():

    # check number of arguments
    if len(sys.argv) != 5:
        print("Usage: python eta.py <km> <avg_speed> <pauze_45> <time_left_today>")
        sys.exit(1)

    # input arguments
    km = sys.argv[1]
    avg_speed = sys.argv[2]
    pause_45 = sys.argv[3]
    time_left_today = sys.argv[4]

    # converting arguments
    try:
        km = km.replace(",", ".")
        km = float(km)

        avg_speed = avg_speed.replace(",", ".")
        avg_speed = float(avg_speed)

        # validating inputs
        if km < 0:
            raise ValueError("Distance cannot be negative.")
        if avg_speed <= 0:
            raise ValueError("Average speed must be greater than 0.")

        if ":" in time_left_today:
            hours, minutes = time_left_today.split(":")
            hours = int(hours)
            minutes = int(minutes)
            time_left_today = timedelta(hours=hours, minutes=minutes)
        else:
            hours = int(time_left_today)
            minutes = 0
            time_left_today = timedelta(hours=hours, minutes=minutes)
        
            # set pause 45 minutes
        if pause_45 not in ["45", "0", "auto"]:
            raise ValueError('Type "45" to add 45 min break, "0" to not add break, or "auto" for auto calculating mode')
        
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)
        
    # use function convert_time to convert time
    travel_time = convert_time(km, avg_speed)
        
    # add pause 45 to travel time
    pause_added = False
    if pause_45 == "45":
        travel_time += timedelta(minutes=45)
        pause_added = True
    elif pause_45 == "auto":
        limit = timedelta(hours=4, minutes=30)
        if travel_time > limit:
            travel_time += timedelta(minutes=45)
            pause_added = True
        
    # print travel time
    print(f"Travel time: {travel_time}")

    # print check if pause was added
    if pause_added:
        print("Pause 45 included: YES")
    else:
        print("Pause 45 included: NO")

    # if travel time is less or equal to time left today then just add travel time to {now}
    if travel_time <= time_left_today:
        eta = datetime.now() + travel_time

    # if travel time is more than time_left_today then add remaining hours, set start too next day 5am and add remaining time
    else:
        remaining_time = travel_time - time_left_today
        today = datetime.now()
        tomorrow = today + timedelta(days=1)
        next_day_start = tomorrow.replace(hour=5, minute=0, second=0, microsecond=0)
        eta = next_day_start + remaining_time

    daily_limit = timedelta(hours=9)
    driven_today = daily_limit - time_left_today

    if driven_today > timedelta(hours=4, minutes=30):
        pause_added = False

    elif driven_today <= timedelta(hours=4, minutes=30):
        remaining_until_break = timedelta(hours=4, minutes=30) - driven_today
        if travel_time > remaining_until_break:
            pause_added = True
        else:
            pause_added = False

    # set ETA format and print
    eta = eta.strftime("%A %d.%m.%Y %H:%M")
    print(eta)

def convert_time(km, avg_speed):
    # calculate hours_decimal as km / speed as float
    hours_decimal = km / avg_speed
    #calculate total minutes by multiplying hours decimal by 60
    total_minutes = int(hours_decimal * 60)
    return timedelta(minutes=total_minutes)

main()