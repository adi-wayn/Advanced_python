# Plugin Manager System - מערכת מנהל פלאגינים

## 📋 תיאור

מערכת דינמית לטעינה והפעלת פלאגינים מקבצי Python בתיקייה. המערכת משתמשת ב-`importlib` ו-`abc.ABC` לטעינה דינמית ובהגדרה של ממשקים מופשטים.

## 🏗️ מבנה הפרויקט

```
Advanced_Python/
├── plugin.py                    # מחלקת בסיס Plugin עם abstractmethod
├── plugin_manager.py            # מנהל הפלאגינים
├── main.py                      # דוגמה שימוש
└── plugins/                     # תיקייה של פלאגינים
    ├── greeter_plugin.py        # פלאגין ברכה
    ├── calculator_plugin.py     # פלאגין חישובים
    ├── logger_plugin.py         # פלאגין יומן
    ├── weather_plugin.py        # פלאגין מזג אוויר
    └── bad_plugin.py            # פלאגין שגיאה (דוגמה)
```

## 🔑 מרכיבים עיקריים

### 1. **Plugin (plugin.py)**

```python
from abc import ABC, abstractmethod

class Plugin(ABC):
    def __init__(self):
        self.name = self.__class__.__name__

    @abstractmethod
    def run(self):
        """מתודה מופשטת שחייבת להיות ממומשת"""
        pass
```

**מאפיינים:**
- מחלקה בסיסית מופשטת (`ABC`)
- מתודה מופשטת `run()` שכל פלאגין חייב לממש
- כל פלאגין יורש מהמחלקה

### 2. **PluginManager (plugin_manager.py)**

**מתודות עיקריות:**

- **`discover_and_load_plugins()`** - טוען דינמית את כל הפלאגינים מהתיקייה
- **`_load_plugin_from_file()`** - טוען פלאגין בודד מקובץ Python
- **`run_all_plugins()`** - מפעיל את כל הפלאגינים בסדר
- **`list_plugins()`** - מציג רשימה של פלאגינים טעונים

**שימוש ב-importlib:**
```python
import importlib.util

spec = importlib.util.spec_from_file_location(module_name, file_path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
```

### 3. **דוגמאות פלאגינים**

כל פלאגין יורש מ-`Plugin` וממומש את `run()`:

#### GreeterPlugin
```python
class GreeterPlugin(Plugin):
    def run(self):
        print("👋 שלום וברוכים הבאים!")
```

#### CalculatorPlugin
```python
class CalculatorPlugin(Plugin):
    def run(self):
        # חישובים סטטיסטיים
        print(f"סכום: {sum(numbers)}")
```

#### WeatherPlugin
```python
class WeatherPlugin(Plugin):
    def run(self):
        # הצגת מזג אוויר
        print(f"תל אביב: {temp}°C")
```

## 🚀 שימוש

### הפעלה בסיסית:

```bash
python main.py
```

### פלט צפוי:

```
============================================================
🔧 מנהל הפלאגינים - סטארט
============================================================

🔍 חיפוש פלאגינים בתיקייה...

✅ טוען פלאגין: GreeterPlugin
✅ טוען פלאגין: CalculatorPlugin
✅ טוען פלאגין: LoggerPlugin
✅ טוען פלאגין: WeatherPlugin
❌ שגיאה בטעינת bad_plugin.py: ...

✨ טוענו בהצלחה 4 פלאגינים

============================================================
📦 4 פלאגינים טעונים:
  1. GreeterPlugin
  2. CalculatorPlugin
  3. LoggerPlugin
  4. WeatherPlugin
============================================================

🚀 הפעלת 4 פלאגינים...

[1] מפעיל GreeterPlugin:
--------------------------------------------------
👋 שלום וברוכים הבאים!
🎯 פלאגין זה רץ בהצלחה
--------------------------------------------------

[2] מפעיל CalculatorPlugin:
--------------------------------------------------
📊 המספרים: [10, 20, ..., 90]
➕ סכום: 450
📈 ממוצע: 50.00
📉 חציון: 50
🎯 סטיית תקן: 26.46
--------------------------------------------------

...
```

## ✨ תכונות

✅ **טעינה דינמית** - ממש דינמי קבצים בזמן ריצה  
✅ **טיפול בשגיאות** - תופס וטיפול בשגיאות בטעינה והפעלה  
✅ **ממשק מופשט** - כל פלאגין חייב לממש `run()`  
✅ **סדר מובטח** - פלאגינים רצים בסדר מיון הקבצים  
✅ **גמישות** - קל להוסיף פלאגינים חדשים  

## 🛠️ הוספת פלאגין חדש

1. צור קובץ בתיקיית `plugins/`:

```python
# plugins/my_plugin.py
from plugin import Plugin

class MyPlugin(Plugin):
    def run(self):
        print("הפלאגין שלי רץ!")
```

2. הפעל את `main.py` - הפלאגין יטען אוטומטית!

## 📚 מושגים משומשים

| מושג | הסבר |
|------|--------|
| **ABC** | Abstract Base Class - מחלקה בסיסית עם מתודות מופשטות |
| **@abstractmethod** | דקוראטור שמכריח מחלקות יורשות לממש את המתודה |
| **importlib** | ספריה לטעינה דינמית של מודולים Python |
| **Dynamic Loading** | טעינת קוד בזמן ריצה, לא בזמן הידור |
| **Plugin Architecture** | תרכובת שמאפשרת הרחבה ללא שינוי קוד ישן |

## 🎯 טיפים

- **קבצים נוסו ב-`_`** (כמו `_helper.py`) יודלגו
- **סדר ביצוע** - לפי סדר מיון הקבצים בשם (אלפביתי)
- **מידע דיבאג** - כל טעינה וביצוע מודפסים עם סמלים 🔍✅❌

## 📖 התייחסות

- [ABC (Abstract Base Classes)](https://docs.python.org/3/library/abc.html)
- [importlib Documentation](https://docs.python.org/3/library/importlib.html)
