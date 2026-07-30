from datetime import datetime

class CalendarTool:
    @staticmethod
    def get_current_time() -> str:
        now = datetime.now()
        return now.strftime("Current Date and Time: %Y-%m-%d %H:%M:%S (%A)")
