from abc import ABC, abstractmethod


class Plugin(ABC):
    """
    מחלקת בסיס לכל הפלאגינים.
    כל פלאגין חייב לרשת מהמחלקה ולממש את המתודה run().
    """

    def __init__(self):
        """אתחול הפלאגין."""
        self.name = self.__class__.__name__

    @abstractmethod
    def run(self):
        """
        מתודה מופשטת שחייבת להיות ממומשת על ידי כל פלאגין.
        זו המתודה שתבוצע כשהפלאגין יופעל.
        """
        pass

    def __repr__(self):
        return f"<{self.name}>"
