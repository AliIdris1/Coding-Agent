"""
This module provides functionality to determine the current timezone and time.
"""

import datetime
import pytz

def get_current_timezone_and_time() -> tuple[str, str]:
    """
    Returns the current timezone and the current time in that timezone.

    Returns:
        tuple[str, str]: A tuple containing the timezone name and the current time string.
    """
    try:
        # Get the local timezone
        timezone_name = "UTC"
        current_time = datetime.datetime.now(datetime.timezone.utc)
        
        # Attempt to get the local timezone if available
        try:
            local_timezone =  datetime.datetime.now(datetime.timezone.utc).astimezone().tzinfo
            if local_timezone:
                timezone_name = str(local_timezone)
                current_time = datetime.datetime.now(pytz.timezone(timezone_name))

        except Exception:
            pass

        # Get the current time in the local timezone
        current_time = datetime.datetime.now(pytz.timezone(timezone_name))
        return timezone_name, current_time.strftime("%Y-%m-%d %H:%M:%S %Z%z")
    except pytz.exceptions.UnknownTimeZoneError as e:
        return "Error", f"Invalid timezone: {e}"
    except Exception as e:
        return "Error", f"An unexpected error occurred: {e}"

if __name__ == "__main__":
    timezone, current_time = get_current_timezone_and_time()
    print(f"Current Timezone: {timezone}")
    print(f"Current Time: {current_time}")
