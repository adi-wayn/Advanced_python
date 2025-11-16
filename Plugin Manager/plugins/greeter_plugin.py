from plugin import Plugin


class GreeterPlugin(Plugin):
    """פלאגין שמדפיס ברכה."""

    def run(self):
        """הדפסת ברכה."""
        print("👋 שלום וברוכים הבאים למנהל הפלאגינים!")
        print("🎯 פלאגין זה רץ בהצלחה")
