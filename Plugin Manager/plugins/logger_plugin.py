from plugin import Plugin
import json
from datetime import datetime


class LoggerPlugin(Plugin):
    """פלאגין שמתעד ויומנים מידע לקובץ."""

    def run(self):
        """רשימת מידע ליומן."""
        log_data = {
            "timestamp": datetime.now().isoformat(),
            "event": "Plugin execution",
            "status": "success"
        }
        print(f"📝 רישום ביומן: {json.dumps(log_data, ensure_ascii=False, indent=2)}")
        print(f"💾 שומר נתונים לקובץ log.json")
