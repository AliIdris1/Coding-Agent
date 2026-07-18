"""
Main module to determine the timezone and display the current time
for a given location.

Author: Your Name
"""

import pytz
from datetime import datetime

def get_current_time_for_timezone(timezone: str):
    """
    Returns the current time for the given timezone.

    Args:
        timezone (str): The timezone string (e.g., 'America/New_York').

    Returns:
        str: Current time in the specified timezone.
    """
    try:
        tz = pytz.timezone(timezone)
        current_time = datetime.now(tz)
        return current_time.strftime('%Y-%m-%d %H:%M:%S')
    except pytz.UnknownTimeZoneError:
        return f"Unknown timezone: {timezone}"

def main():
    print("Welcome to the Timezone and Current Time Checker!")

    while True:
        print("\nAvailable timezones can be found here: https://en.wikipedia.org/wiki/List_of_tz_database_time_zones")
        timezone = input("\nEnter a timezone (e.g., 'America/New_York') or 'exit' to quit: ").strip()
        if timezone.lower() == 'exit':
            print("Goodbye!")
            break

        current_time = get_current_time_for_timezone(timezone)
        print(f"Current time in {timezone}: {current_time}")

if __name__ == "__main__":
    main()