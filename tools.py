from smolagents import tool
import pytz
import datetime


@tool
def get_characters_in_common(arg1: str, arg2: int) -> str:
    """A tool that counts the number characters two string have in common.

    Args:
        arg1: the first argument
        arg2: the second argument
    """
    count = 0
    for i in set(arg1):
        if i in set(arg2):
            count += 1
    return f"The number of common characters between '{arg1}' and '{arg2}' is: {count}"


@tool
def get_current_time_in_timezone(timezone: str) -> str:
    """A tool that fetches the current local time in a specified timezone.

    Args:
        timezone: A string representing a valid timezone (e.g., 'America/New_York').
    """
    try:
        # Create timezone object
        tz = pytz.timezone(timezone)
        # Get current time in the timezone
        local_time = datetime.datetime.now(tz).strftime("%Y-%m-%d %H:%M:%S")
        return f"The current local time in {timezone} is: {local_time}"
    except Exception as e:
        return f"Error fetching time for timezone '{timezone}': {str(e)}"
