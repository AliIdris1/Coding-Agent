"""
Timezone Clock Application

This application retrieves the current time and timezone of the user.
"""

import datetime
import pytz


def get_current_time_and_timezone(timezone: str) -> str:
    """
    Gets the current time and timezone based on the provided timezone.

    :param timezone: The timezone to retrieve the time for.
    :return: A formatted string of the current time and timezone.
    """
    tz = pytz.timezone(timezone)
    current_time = datetime.datetime.now(tz)
    return current_time.strftime('%Y-%m-%d %H:%M:%S %Z%z')


def main():
    """
    Main function to run the application.
    """
    print("Welcome to the Timezone Clock Application!")
    timezone = input("Please enter your timezone (e.g., 'America/New_York'): ")
    try:
        current_time = get_current_time_and_timezone(timezone)
        print(f'Current time in {timezone}: {current_time}')
    except pytz.UnknownTimeZoneError:
        print("Unknown timezone! Please check the timezone name.")


if __name__ == '__main__':
    main()