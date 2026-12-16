import os
import sys

if getattr(sys, 'frozen', False):
    BASE_DIR = sys._MEIPASS
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

LOG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "activator.log")

SOFTWARE_PATHS = {
    "mastercam": [
        r"C:\Program Files\CNC Software\Mastercam 2018",
        r"C:\Program Files\CNC Software\Mastercam 2019",
        r"C:\Program Files\CNC Software\Mastercam 2020",
        r"C:\Program Files\CNC Software\Mastercam 2021",
        r"C:\Program Files\CNC Software\Mastercam 2022",
        r"C:\Program Files\CNC Software\Mastercam 2023",
        r"C:\Program Files\CNC Software\Mastercam 2024",
        r"C:\Program Files\CNC Software\Mastercam 2025",
        r"C:\Program Files\CNC Software\Mastercam 2026",
        r"C:\Program Files\CNC Software\Mastercam 2027",
        r"C:\Program Files\CNC Software\Mastercam 2028",
        r"C:\Program Files (x86)\CNC Software\Mastercam 2018",
        r"C:\Program Files (x86)\CNC Software\Mastercam 2019",
        r"C:\Program Files (x86)\CNC Software\Mastercam 2020",
        r"C:\Program Files (x86)\CNC Software\Mastercam 2021",
        r"C:\Program Files (x86)\CNC Software\Mastercam 2022",
        r"C:\Program Files (x86)\CNC Software\Mastercam 2023",
        r"C:\Program Files (x86)\CNC Software\Mastercam 2024",
        r"C:\Program Files (x86)\CNC Software\Mastercam 2025",
        r"C:\Program Files (x86)\CNC Software\Mastercam 2026",
        r"C:\Program Files (x86)\CNC Software\Mastercam 2027"
    ],
    "compass": [
        r"C:\Program Files\АСКОН\Компас-3D V21",
        r"C:\Program Files\АСКОН\Компас-3D V22",
        r"C:\Program Files\АСКОН\Компас-3D V23",
        r"C:\Program Files (x86)\АСКОН\Компас-3D V21",
        r"C:\Program Files (x86)\АСКОН\Компас-3D V22",
        r"C:\Program Files (x86)\АСКОН\Компас-3D V23"
    ]
}

VERSIONS = {
    "mastercam": ["2018", "2019", "2020", "2021", "2022", "2023", "2024", "2025", "2026", "2027", "2028"],
    "compass": ["V21", "V22", "V23"]
}
