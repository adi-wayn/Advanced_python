from plugin import Plugin


class BadPlugin(Plugin):
    """פלאגין שגוי שקורא שגיאה (לדוגמה)."""

    def run(self):
        """ביצוע פעולה שגורמת לשגיאה."""
        # דוגמה לטיפול בשגיאות - פלאגין זה יגרום לשגיאה
        result = 10 / 0  # ZeroDivisionError
        print(result)
