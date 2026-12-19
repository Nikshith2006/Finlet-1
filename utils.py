from datetime import datetime, timedelta
from dateutil import parser as date_parser
import pytz


def detect_spoken_date(text):
    text = text.lower().strip()
    ist = pytz.timezone("Asia/Kolkata")
    today = datetime.now(ist)

    if "day before yesterday" in text:
        return (today - timedelta(days=2)).strftime("%Y-%m-%d")

    if "yesterday" in text:
        return (today - timedelta(days=1)).strftime("%Y-%m-%d")

    if "today" in text:
        return today.strftime("%Y-%m-%d")

    try:
        parsed = date_parser.parse(text, fuzzy=True, default=today)
        return parsed.strftime("%Y-%m-%d")
    except (ValueError, OverflowError):
        return today.strftime("%Y-%m-%d")
