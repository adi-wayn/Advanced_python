"""
מדריך למתפתחים - Plugin Manager Architecture

קובץ זה מסביר את הארכיטקטורה המלאה של מנהל הפלאגינים
וכיצד להרחיב את המערכת.
"""

# ============================================================
# 1. מבנה מחלקת Plugin הבסיסית
# ============================================================

"""
from abc import ABC, abstractmethod

class Plugin(ABC):
    '''
    מחלקה בסיסית מופשטת (Abstract) שכל פלאגין חייב לרשת ממנה.
    
    מאפיינים:
    - name: שם הפלאגין (מוגדר אוטומטית מ-__class__.__name__)
    - abstract method run(): כל פלאגין חייב לממש זו
    '''
    
    def __init__(self):
        self.name = self.__class__.__name__
    
    @abstractmethod
    def run(self):
        pass
"""

# ============================================================
# 2. PluginManager - עקרונות עבודה
# ============================================================

"""
PluginManager מבצע 3 שלבים עיקריים:

א) גילוי (Discovery):
   - סורק את כל הקבצים בתיקייה
   - מחפש קבצים .py שאינם מתחילים ב-_

ב) טעינה דינמית (Dynamic Loading):
   - משתמש ב-importlib.util.spec_from_file_location()
   - טוען את מודול Python בזמן ריצה
   - חפש מחלקה שיורשת מ-Plugin

ג) הפעלה (Execution):
   - קוראת ל-run() של כל פלאגין
   - טופלת בשגיאות אם קורות
"""

# ============================================================
# 3. תהליך Importlib - דוגמה
# ============================================================

"""
שלבי טעינה דינמית:

1. יצור spec לקובץ:
   spec = importlib.util.spec_from_file_location(name, path)

2. יצור מודול מה-spec:
   module = importlib.util.module_from_spec(spec)

3. הרצת קוד המודול:
   spec.loader.exec_module(module)

4. גישה למחלקות במודול:
   for attr_name in dir(module):
       attr = getattr(module, attr_name)
       if isinstance(attr, type) and issubclass(attr, Plugin):
           plugin = attr()
"""

# ============================================================
# 4. דוגמה למימוש פלאגין
# ============================================================

"""
# plugins/my_plugin.py

from plugin import Plugin
import time

class TimerPlugin(Plugin):
    '''פלאגין שמודד זמן ביצוע'''
    
    def run(self):
        start = time.time()
        
        # ביצוע משהו
        total = sum(range(1000000))
        
        elapsed = time.time() - start
        print(f"זמן ביצוע: {elapsed:.4f} שניות")
"""

# ============================================================
# 5. תכונות מתקדמות ואפשרויות הרחבה
# ============================================================

"""
A) פלאגינים עם state:
   class StatefulPlugin(Plugin):
       def __init__(self):
           super().__init__()
           self.state = {}
           self.call_count = 0
       
       def run(self):
           self.call_count += 1
           self.state['last_run'] = datetime.now()

B) פלאגינים עם dependencies:
   class DatabasePlugin(Plugin):
       def __init__(self, db_connection):
           super().__init__()
           self.db = db_connection
       
       def run(self):
           self.db.query("SELECT ...")

C) פלאגינים עם קונפיגורציה:
   class ConfigurablePlugin(Plugin):
       def __init__(self, config=None):
           super().__init__()
           self.config = config or {}
       
       def run(self):
           setting = self.config.get('key', 'default')

D) פלאגינים אסינכרוני:
   class AsyncPlugin(Plugin):
       async def run(self):
           await async_operation()
"""

# ============================================================
# 6. דוגמה ל-PluginManager מורחב
# ============================================================

"""
from plugin_manager import PluginManager
from typing import Callable

class AdvancedPluginManager(PluginManager):
    '''PluginManager עם תכונות מתקדמות'''
    
    def __init__(self, plugin_directory):
        super().__init__(plugin_directory)
        self.hooks = {}  # hooks למחזוריות של lifecycle
    
    def register_hook(self, name: str, callback: Callable):
        '''רישום hook לאירוע מסוים'''
        if name not in self.hooks:
            self.hooks[name] = []
        self.hooks[name].append(callback)
    
    def _trigger_hook(self, name: str, *args, **kwargs):
        '''הפעלת hook'''
        for callback in self.hooks.get(name, []):
            callback(*args, **kwargs)
    
    def run_all_plugins(self):
        '''הפעלה עם hooks'''
        self._trigger_hook('before_run_all')
        
        for plugin in self.plugins:
            self._trigger_hook('before_run_plugin', plugin)
            try:
                plugin.run()
                self._trigger_hook('after_run_plugin', plugin, None)
            except Exception as e:
                self._trigger_hook('plugin_error', plugin, e)
        
        self._trigger_hook('after_run_all')
"""

# ============================================================
# 7. Best Practices
# ============================================================

"""
✅ יעשר:
   - כתוב docstrings ברורים לכל פלאגין
   - טיפול בשגיאות בתוך run()
   - שמור על עקרון Single Responsibility
   - השתמש בlogging במקום print כאשר אפשר
   - בדוק את הפלאגין לפני הוספתו

❌ אל תעשה:
   - אל תשמור state גלובלי בפלאגינים
   - אל תטמן תלויות חיצוניות לא מתועדות
   - אל תכתוב קוד שקשה להבין
   - אל תשנה משתנים של מנהל הפלאגינים מפלאגין
   - אל תעשה importlib ללא try-except
"""

# ============================================================
# 8. בדיקות (Unit Testing)
# ============================================================

"""
import unittest
from plugin_manager import PluginManager
from plugin import Plugin

class TestPluginManager(unittest.TestCase):
    
    def setUp(self):
        self.manager = PluginManager('test_plugins')
    
    def test_load_plugins(self):
        count = self.manager.discover_and_load_plugins()
        self.assertGreaterEqual(count, 0)
    
    def test_plugin_inheritance(self):
        for plugin in self.manager.plugins:
            self.assertIsInstance(plugin, Plugin)
            self.assertTrue(hasattr(plugin, 'run'))
            self.assertTrue(callable(plugin.run))
    
    def test_plugin_has_name(self):
        for plugin in self.manager.plugins:
            self.assertTrue(hasattr(plugin, 'name'))
            self.assertIsInstance(plugin.name, str)

if __name__ == '__main__':
    unittest.main()
"""

# ============================================================
# 9. מקרי שימוש של Plugin Manager
# ============================================================

"""
1️⃣  מערכות אנליטיקה:
   - PluginManager טוען סוגים שונים של מנתח נתונים
   - כל פלאגין מעבד מידע אחר
   - התוצאות מתאגדות

2️⃣  מערכות validation:
   - כל פלאגין בוחן היבט אחר של הנתונים
   - PluginManager מריץ את כל בדיקות ה-validation

3️⃣  Pipeline עיבוד:
   - כל פלאגין מהווה שלב בpipeline
   - PluginManager מבטח הרצה בסדר הנכון

4️⃣  מערכות plugin מודרניות:
   - Web browsers (Chrome extensions)
   - IDE (VS Code extensions)
   - Media players (VLC plugins)

5️⃣  מערכות modular:
   - אפליקציות גדולות המתחלקות לחלקים ניתנים להחלפה
   - קלות בתחזוקה ו-debugging
"""

# ============================================================
# 10. ביצועים ודיבאגינג
# ============================================================

"""
# כדי להוסיף logging וביצועים:

import logging
import time

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class MonitoredPluginManager(PluginManager):
    def run_all_plugins(self):
        for plugin in self.plugins:
            start = time.time()
            logger.info(f'מתחיל {plugin.name}')
            try:
                plugin.run()
                elapsed = time.time() - start
                logger.info(f'{plugin.name} הצליח ({elapsed:.2f}s)')
            except Exception as e:
                logger.error(f'{plugin.name} נכשל: {e}')
"""

print(__doc__)
