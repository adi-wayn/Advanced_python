"""
דוגמאות שימוש מתקדמות למנהל הפלאגינים
"""

from plugin_manager import PluginManager
from plugin import Plugin


class CustomPlugin(Plugin):
    """דוגמה לפלאגין מותאם אישית."""

    def __init__(self):
        super().__init__()
        self.execution_count = 0

    def run(self):
        """ביצוע עם ספירה."""
        self.execution_count += 1
        print(f"🎬 ביצוע #{self.execution_count}")
        print(f"שם הפלאגין: {self.name}")
        print(f"סוג: {self.__class__.__module__}")


def example_manual_plugin_execution():
    """דוגמה 1: הפעלה ידנית של פלאגינים ספציפיים."""
    print("📌 דוגמה 1: הפעלה ידנית")
    print("=" * 60)

    manager = PluginManager("plugins")
    manager.discover_and_load_plugins()

    # הפעלת רק הפלאגינים שנבחרו
    print("\n🎯 הפעלת פלאגינים ספציפיים:")
    for plugin in manager.plugins[:2]:  # רק 2 ראשונים
        print(f"\nהפעלת {plugin.name}:")
        try:
            plugin.run()
        except Exception as e:
            print(f"⚠️  שגיאה: {type(e).__name__}: {e}")


def example_filter_plugins():
    """דוגמה 2: סינון פלאגינים לפי שם."""
    print("\n📌 דוגמה 2: סינון פלאגינים")
    print("=" * 60)

    manager = PluginManager("plugins")
    manager.discover_and_load_plugins()

    # סינון פלאגינים שהשם שלהם מכיל "plugin"
    filtered = [p for p in manager.plugins if "plugin" in p.name.lower()]
    print(f"\n🔍 נמצאו {len(filtered)} פלאגינים:")
    for plugin in filtered:
        print(f"  • {plugin.name}")


def example_conditional_execution():
    """דוגמה 3: הפעלה תנאותית."""
    print("\n📌 דוגמה 3: הפעלה תנאותית")
    print("=" * 60)

    manager = PluginManager("plugins")
    num_loaded = manager.discover_and_load_plugins()

    print(f"\n✨ טוענו {num_loaded} פלאגינים")

    # הפעלה רק אם יש לפחות 3 פלאגינים
    if len(manager.plugins) >= 3:
        print("🚀 מספיק פלאגינים, מפעיל...")
        for plugin in manager.plugins[::2]:  # כל 2 פלאגין
            try:
                print(f"\nהפעלת {plugin.name}:")
                plugin.run()
            except Exception as e:
                print(f"⚠️  דילוג בגלל: {str(e)[:50]}")
    else:
        print("❌ לא מספיק פלאגינים להפעלה")


def example_plugin_statistics():
    """דוגמה 4: סטטיסטיקה על הפלאגינים."""
    print("\n📌 דוגמה 4: סטטיסטיקה על פלאגינים")
    print("=" * 60)

    manager = PluginManager("plugins")
    manager.discover_and_load_plugins()

    print(f"\n📊 דוח סטטיסטי:")
    print(f"  סה״כ פלאגינים: {len(manager.plugins)}")
    print(f"  שמות פלאגינים:")

    for i, plugin in enumerate(manager.plugins, 1):
        print(f"    {i}. {plugin.name} ({len(plugin.name)} תווים)")

    avg_name_length = sum(len(p.name) for p in manager.plugins) / len(manager.plugins)
    print(f"  ממוצע אורך שם: {avg_name_length:.1f} תווים")


def example_safe_execution():
    """דוגמה 5: הפעלה בטוחה עם טיפול בשגיאות מתקדם."""
    print("\n📌 דוגמה 5: הפעלה בטוחה")
    print("=" * 60)

    manager = PluginManager("plugins")
    manager.discover_and_load_plugins()

    successful = []
    failed = []

    print("\n🔐 ביצוע בטוח של כל פלאגין:")
    for plugin in manager.plugins:
        try:
            print(f"  [{plugin.name}] ... ", end="")
            plugin.run()
            successful.append(plugin.name)
            print("✅")
        except Exception as e:
            failed.append((plugin.name, str(e)))
            print(f"❌ ({type(e).__name__})")

    print(f"\n📈 תוצאות:")
    print(f"  ✅ הצליחו: {len(successful)}")
    print(f"  ❌ נכשלו: {len(failed)}")

    if failed:
        print("\nפלאגינים שנכשלו:")
        for name, error in failed:
            print(f"  • {name}: {error[:40]}...")


# ריצת כל הדוגמאות
if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("🎓 דוגמאות שימוש מתקדמות - Plugin Manager")
    print("=" * 60)

    try:
        example_manual_plugin_execution()
        example_filter_plugins()
        example_conditional_execution()
        example_plugin_statistics()
        example_safe_execution()
    except FileNotFoundError:
        print("❌ תיקיית plugins לא נמצאה. הפעל main.py קודם.")

    print("\n" + "=" * 60)
    print("✨ סיום דוגמאות")
    print("=" * 60 + "\n")
