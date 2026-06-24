import dateparser
from datetime import datetime, timedelta


class TimeParser:

    def __init__(self, hours=24):
        self.window = timedelta(hours=hours)

    def is_fresh(self, date_text):

        if not date_text:
            return False

        parsed = dateparser.parse(date_text)

        if not parsed:
            return False

        return parsed >= datetime.now() - self.window