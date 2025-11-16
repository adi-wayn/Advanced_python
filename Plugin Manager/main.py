"""
דוגמה להשתמש במנהל הפלאגינים

יוצר מנהל פלאגינים, טוען את כל הפלאגינים מתיקייה,
ומפעיל אותם בסדר מסוים.
"""

from plugin_manager import PluginManager
import os


def main():
    # יוצר את תיקיית הפלאגינים אם היא לא קיימת
    plugins_dir = "plugins"
    os.makedirs(plugins_dir, exist_ok=True)

    # יוצר מנהל פלאגינים
    print("=" * 60)
    print("🔧 מנהל הפלאגינים - סטארט")
    print("=" * 60)
    print()

    manager = PluginManager(plugins_dir)

    # טוען ומגלה פלאגינים
    print("🔍 חיפוש פלאגינים בתיקייה...")
    print()
    num_loaded = manager.discover_and_load_plugins()
    
    print(f"\n✨ טוענו בהצלחה {num_loaded} פלאגינים\n")

    # מציג את הפלאגינים
    print("=" * 60)
    manager.list_plugins()
    print("=" * 60)
    print()

    # מפעיל את כל הפלאגינים
    manager.run_all_plugins()

    print("=" * 60)
    print("✅ הגמור")
    print("=" * 60)


if __name__ == "__main__":
    main()
