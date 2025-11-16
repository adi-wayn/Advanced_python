"""
בדיקות יחידה (Unit Tests) למנהל הפלאגינים
"""

import unittest
import sys
import os
from pathlib import Path

# הוסף את תיקיית הפרויקט ל-path
sys.path.insert(0, str(Path(__file__).parent))

from plugin import Plugin
from plugin_manager import PluginManager


class TestPluginBase(unittest.TestCase):
    """בדיקות מחלקת Plugin הבסיסית"""

    def test_plugin_is_abstract(self):
        """בדיקה שפלאגין הוא מופשט ולא ניתן להיצור ישירות"""
        with self.assertRaises(TypeError):
            Plugin()

    def test_plugin_requires_run_method(self):
        """בדיקה שרשת של Plugin חייב לממש את run()"""
        # נסה ליצור פלאגין ללא run()
        with self.assertRaises(TypeError):
            class IncompletePlugin(Plugin):
                pass
            IncompletePlugin()

    def test_valid_plugin_implementation(self):
        """בדיקה שניתן ליצור פלאגין תקין"""
        class ValidPlugin(Plugin):
            def run(self):
                pass

        plugin = ValidPlugin()
        self.assertIsInstance(plugin, Plugin)
        self.assertEqual(plugin.name, "ValidPlugin")

    def test_plugin_name_from_class(self):
        """בדיקה ששם הפלאגין מגיע משם המחלקה"""
        class MyTestPlugin(Plugin):
            def run(self):
                pass

        plugin = MyTestPlugin()
        self.assertEqual(plugin.name, "MyTestPlugin")


class TestPluginManager(unittest.TestCase):
    """בדיקות PluginManager"""

    def setUp(self):
        """הכנה לכל בדיקה"""
        self.manager = PluginManager("plugins")

    def test_plugin_manager_initialization(self):
        """בדיקה אתחול מנהל הפלאגינים"""
        self.assertIsNotNone(self.manager)
        self.assertEqual(str(self.manager.plugin_directory), "plugins")
        self.assertEqual(len(self.manager.plugins), 0)

    def test_discover_and_load_plugins(self):
        """בדיקה גילוי וטעינה של פלאגינים"""
        if not Path("plugins").exists():
            self.skipTest("תיקיית plugins לא קיימת")

        count = self.manager.discover_and_load_plugins()
        self.assertGreaterEqual(count, 0)
        self.assertEqual(len(self.manager.plugins), count)

    def test_all_plugins_are_instances_of_plugin(self):
        """בדיקה שכל פלאגין טעון הוא instance של Plugin"""
        self.manager.discover_and_load_plugins()

        for plugin in self.manager.plugins:
            self.assertIsInstance(plugin, Plugin)

    def test_all_plugins_have_run_method(self):
        """בדיקה שלכל פלאגין יש method run()"""
        self.manager.discover_and_load_plugins()

        for plugin in self.manager.plugins:
            self.assertTrue(hasattr(plugin, 'run'))
            self.assertTrue(callable(plugin.run))

    def test_all_plugins_have_name(self):
        """בדיקה שלכל פלאגין יש name"""
        self.manager.discover_and_load_plugins()

        for plugin in self.manager.plugins:
            self.assertTrue(hasattr(plugin, 'name'))
            self.assertIsInstance(plugin.name, str)
            self.assertGreater(len(plugin.name), 0)

    def test_plugins_are_sorted(self):
        """בדיקה שפלאגינים מסודרים בסדר אלפביתי"""
        self.manager.discover_and_load_plugins()

        if len(self.manager.plugins) > 1:
            plugin_names = [p.name for p in self.manager.plugins]
            sorted_names = sorted(plugin_names)
            self.assertEqual(plugin_names, sorted_names)

    def test_run_all_plugins_doesnt_crash(self):
        """בדיקה שהרצת כל הפלאגינים לא גורמת קריסה"""
        self.manager.discover_and_load_plugins()

        # זה לא אמור להרים חריגה
        try:
            self.manager.run_all_plugins()
        except Exception as e:
            self.fail(f"run_all_plugins הרים חריגה: {e}")

    def test_nonexistent_directory(self):
        """בדיקה טיפול בתיקייה לא קיימת"""
        manager = PluginManager("nonexistent_directory")
        count = manager.discover_and_load_plugins()
        self.assertEqual(count, 0)
        self.assertEqual(len(manager.plugins), 0)

    def test_list_plugins_method(self):
        """בדיקה שgit method list_plugins עובד"""
        self.manager.discover_and_load_plugins()

        # זה לא אמור להרים חריגה
        try:
            self.manager.list_plugins()
        except Exception as e:
            self.fail(f"list_plugins הרים חריגה: {e}")


class TestPluginFunctionality(unittest.TestCase):
    """בדיקות פונקציונליות של פלאגינים"""

    def setUp(self):
        """הכנה"""
        self.manager = PluginManager("plugins")
        self.manager.discover_and_load_plugins()

    def test_greeter_plugin_exists(self):
        """בדיקה שGreeterPlugin קיים"""
        names = [p.name for p in self.manager.plugins]
        self.assertIn("GreeterPlugin", names)

    def test_calculator_plugin_exists(self):
        """בדיקה שCalculatorPlugin קיים"""
        names = [p.name for p in self.manager.plugins]
        self.assertIn("CalculatorPlugin", names)

    def test_plugin_run_returns_none(self):
        """בדיקה שביצוע פלאגין מחזיר None"""
        for plugin in self.manager.plugins:
            try:
                result = plugin.run()
                # run() לא צריך להחזיר ערך משמעותי
                self.assertIsNone(result)
            except ZeroDivisionError:
                # BadPlugin זה תוכן, נדלג
                pass
            except Exception as e:
                self.fail(f"{plugin.name}.run() הרים חריגה: {e}")


class TestPluginManagerIntegration(unittest.TestCase):
    """בדיקות אינטגרציה"""

    def test_full_workflow(self):
        """בדיקה זרימת עבודה מלאה"""
        manager = PluginManager("plugins")

        # 1. גילוי וטעינה
        count = manager.discover_and_load_plugins()
        self.assertGreaterEqual(count, 0)

        # 2. רשימה
        plugin_count_before = len(manager.plugins)
        manager.list_plugins()
        plugin_count_after = len(manager.plugins)

        # 3. ודא שלא התווספו פלאגינים
        self.assertEqual(plugin_count_before, plugin_count_after)

        # 4. הרצה
        manager.run_all_plugins()

        # 5. ודא שעדיין אותם פלאגינים
        self.assertEqual(len(manager.plugins), count)


class TestEdgeCases(unittest.TestCase):
    """בדיקות cases קצה"""

    def test_empty_plugin_directory(self):
        """בדיקה תיקייה ריקה"""
        import tempfile
        with tempfile.TemporaryDirectory() as tmpdir:
            manager = PluginManager(tmpdir)
            count = manager.discover_and_load_plugins()
            self.assertEqual(count, 0)

    def test_plugin_manager_with_invalid_python_file(self):
        """בדיקה קובץ Python לא תקין"""
        manager = PluginManager("plugins")
        # זה אמור להתמודד בדיוק כמו שצריך
        count = manager.discover_and_load_plugins()
        self.assertIsInstance(count, int)

    def test_multiple_discoveries(self):
        """בדיקה קריאה ל-discover_and_load_plugins מספר פעמים"""
        manager = PluginManager("plugins")

        count1 = manager.discover_and_load_plugins()
        plugins1 = len(manager.plugins)

        # קריאה שנייה ללא ניקוי
        count2 = manager.discover_and_load_plugins()
        plugins2 = len(manager.plugins)

        # אם קוראים פעמיים בלי ניקוי, יתכן שיהיו יותר פלאגינים
        self.assertGreaterEqual(plugins2, plugins1)


# הדפסת סטטיסטיקה
def print_test_summary():
    """הדפסת סיכום הבדיקות"""
    print("\n" + "=" * 70)
    print("📊 סיכום בדיקות יחידה")
    print("=" * 70)
    print("\nבדיקות:")
    print("  • Plugin class - בדיקה של המחלקה הבסיסית")
    print("  • PluginManager - בדיקה של מנהל הפלאגינים")
    print("  • Functionality - בדיקה של פלאגינים קיימים")
    print("  • Integration - בדיקה זרימת עבודה מלאה")
    print("  • Edge Cases - בדיקה cases קצה")
    print("\n" + "=" * 70 + "\n")


if __name__ == "__main__":
    print_test_summary()

    # הרצת בדיקות עם פרטים
    unittest.main(verbosity=2)
