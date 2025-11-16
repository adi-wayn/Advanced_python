from plugin import Plugin
import random


class WeatherPlugin(Plugin):
    """פלאגין שמחזיר מידע מזג אוויר."""

    def run(self):
        """הצגת מידע מזג אוויר (סימולציה)."""
        cities = ["תל אביב", "ירושלים", "חיפה", "באר שבע", "עפולה"]
        temps = [random.randint(15, 35) for _ in range(len(cities))]
        
        print("🌤️  דוח מזג אוויר:")
        for city, temp in zip(cities, temps):
            print(f"  {city}: {temp}°C")
