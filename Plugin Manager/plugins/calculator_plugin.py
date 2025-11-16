from plugin import Plugin
import statistics


class CalculatorPlugin(Plugin):
    """פלאגין שמבצע חישובים סטטיסטיים."""

    def run(self):
        """ביצוע חישובים."""
        numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90]
        
        print(f"📊 המספרים: {numbers}")
        print(f"➕ סכום: {sum(numbers)}")
        print(f"📈 ממוצע: {statistics.mean(numbers):.2f}")
        print(f"📉 חציון: {statistics.median(numbers)}")
        print(f"🎯 סטיית תקן: {statistics.stdev(numbers):.2f}")
