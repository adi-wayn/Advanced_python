import importlib.util
import os
from pathlib import Path
from typing import List, Type

from plugin import Plugin


class PluginManager:
    """
    מנהל פלאגינים המטען דינמית קבצי .py בתיקייה ומפעיל אותם.
    """

    def __init__(self, plugin_directory: str):
        """
        אתחול מנהל הפלאגינים.
        
        Args:
            plugin_directory: נתיב התיקייה המכילה את הפלאגינים
        """
        self.plugin_directory = Path(plugin_directory)
        self.plugins: List[Plugin] = []

    def discover_and_load_plugins(self) -> int:
        """
        מגלה ותוקע דינמית את כל הפלאגינים בתיקייה.
        
        Returns:
            מספר הפלאגינים שטוענו בהצלחה
        """
        if not self.plugin_directory.exists():
            print(f"❌ התיקייה '{self.plugin_directory}' לא קיימת")
            return 0

        plugin_count = 0

        # סריקת כל הקבצים בתיקייה
        for file_path in sorted(self.plugin_directory.glob("*.py")):
            # דלג על קבצי __init__ ו-plugin.py
            if file_path.name.startswith("_"):
                continue

            try:
                plugin = self._load_plugin_from_file(file_path)
                if plugin:
                    self.plugins.append(plugin)
                    plugin_count += 1
                    print(f"✅ טוען פלאגין: {plugin.name}")
            except Exception as e:
                print(f"❌ שגיאה בטעינת {file_path.name}: {e}")

        return plugin_count

    def _load_plugin_from_file(self, file_path: Path) -> Plugin:
        """
        טוען פלאגין בודד מקובץ Python.
        
        Args:
            file_path: נתיב הקובץ
            
        Returns:
            אובייקט Plugin או None אם לא נמצא
        """
        # ייצור שם מודול ייחודי
        module_name = f"plugin_{file_path.stem}"

        # טעינה דינמית של המודול
        spec = importlib.util.spec_from_file_location(module_name, file_path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)

        # חיפוש מחלקה שיורשת מ-Plugin בתוך המודול
        for attr_name in dir(module):
            attr = getattr(module, attr_name)
            # בדיקה אם זו מחלקה שיורשת מ-Plugin (ולא Plugin עצמה)
            if (
                isinstance(attr, type)
                and issubclass(attr, Plugin)
                and attr is not Plugin
            ):
                return attr()

        return None

    def run_all_plugins(self):
        """
        מפעיל את כל הפלאגינים בסדר הטעינה שלהם.
        """
        if not self.plugins:
            print("⚠️  לא נמצאו פלאגינים לביצוע")
            return

        print(f"\n🚀 הפעלת {len(self.plugins)} פלאגינים...\n")

        for idx, plugin in enumerate(self.plugins, 1):
            print(f"[{idx}] מפעיל {plugin.name}:")
            print("-" * 50)
            try:
                plugin.run()
            except Exception as e:
                print(f"❌ שגיאה בהפעלת {plugin.name}: {e}")
            print("-" * 50)
            print()

    def list_plugins(self):
        """
        מציג רשימה של כל הפלאגינים שטוענו.
        """
        if not self.plugins:
            print("אין פלאגינים טעונים")
            return

        print(f"📦 {len(self.plugins)} פלאגינים טעונים:")
        for idx, plugin in enumerate(self.plugins, 1):
            print(f"  {idx}. {plugin.name}")


# דוגמה לשימוש
if __name__ == "__main__":
    # יוצר את תיקיית הפלאגינים אם היא לא קיימת
    plugins_dir = "plugins"
    os.makedirs(plugins_dir, exist_ok=True)

    # יוצר מנהל פלאגינים
    manager = PluginManager(plugins_dir)

    # טוען ומגלה פלאגינים
    num_loaded = manager.discover_and_load_plugins()
    print(f"\n טועו בהצלחה {num_loaded} פלאגינים\n")

    # מציג את הפלאגינים
    manager.list_plugins()

    # מפעיל את כל הפלאגינים
    manager.run_all_plugins()
