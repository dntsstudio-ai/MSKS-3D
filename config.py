import os
import sys

# Определяем базовую директорию
if getattr(sys, 'frozen', False):
    # Запущено как exe (файлы в temp папке sys._MEIPASS)
    BASE_DIR = sys._MEIPASS
else:
    # Запущено как скрипт
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

PATCHES_DIR = os.path.join(BASE_DIR, "patches")
LOG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "activator.log")

SOFTWARE_PATHS = {
    "mastercam": [
        r"C:\Program Files\CNC Software\Mastercam 2026",
        r"C:\Program Files\CNC Software\Mastercam 2027",
        r"C:\Program Files\CNC Software\Mastercam 2028",
        r"C:\Program Files (x86)\CNC Software\Mastercam 2026",
        r"C:\Program Files (x86)\CNC Software\Mastercam 2027"
    ],
    "compass": [
        r"C:\Program Files\АСКОН\Компас-3D V21",
        r"C:\Program Files\АСКОН\Компас-3D V22",
        r"C:\Program Files\АСКОН\Компас-3D V23",
        r"C:\Program Files (x86)\АСКОН\Компас-3D V21",
        r"C:\Program Files (x86)\АСКОН\Компас-3D V22"
    ]
}

VERSIONS = {
    "mastercam": ["2026", "2027", "2028"],
    "compass": ["V21", "V22", "V23"]
}
