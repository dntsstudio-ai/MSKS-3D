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

LANGUAGES = {
    "ru": {
        "title": "KeyActivator Pro",
        "software_label": "Программа:",
        "version_label": "Версия:",
        "path_label": "Путь к ПО:",
        "path_example": "Пример: C:\\Program Files\\CNC Software\\Mastercam 2026",
        "start_btn": "ЗАПУСТИТЬ АКТИВАЦИЮ",
        "status_label": "Статус",
        "key_label": "Лицензионный ключ",
        "license_path_label": "Путь к файлу лицензии",
        "ready": "Готов к работе",
        "init": "Инициализация...",
        "searching": "Поиск установки ПО...",
        "patching": "Проверка патчей...",
        "creating_license": "Создание файла лицензии...",
        "registry": "Запись в реестр...",
        "done": "Активация завершена!",
        "success_title": "Успех",
        "success_msg": "Активация завершена.\n\nКлюч: {key}\n\nФайл лицензии: {path}\n\nПерезапустите программу.",
        "error_title": "Ошибка",
        "file_busy": "Файл занят. Перезагрузить компьютер?",
        "not_found": "Программа не найдена. Введите путь вручную."
    },
    "en": {
        "title": "KeyActivator Pro",
        "software_label": "Software:",
        "version_label": "Version:",
        "path_label": "Path to Software:",
        "path_example": "Example: C:\\Program Files\\CNC Software\\Mastercam 2026",
        "start_btn": "START ACTIVATION",
        "status_label": "Status",
        "key_label": "License Key",
        "license_path_label": "License File Path",
        "ready": "Ready to work",
        "init": "Initializing...",
        "searching": "Searching for installation...",
        "patching": "Checking patches...",
        "creating_license": "Creating license file...",
        "registry": "Writing to registry...",
        "done": "Activation completed!",
        "success_title": "Success",
        "success_msg": "Activation completed.\n\nKey: {key}\n\nLicense file: {path}\n\nRestart the program.",
        "error_title": "Error",
        "file_busy": "File is busy. Restart computer?",
        "not_found": "Program not found. Enter path manually."
    }
}

THEMES = {
    "light": {
        "bg": "#ffffff",
        "fg": "#333333",
        "btn_bg": "#4CAF50",
        "btn_fg": "#ffffff",
        "label_fg": "#666666",
        "progress_bg": "#4CAF50"
    },
    "dark": {
        "bg": "#2b2b2b",
        "fg": "#ffffff",
        "btn_bg": "#4CAF50",
        "btn_fg": "#ffffff",
        "label_fg": "#bbbbbb",
        "progress_bg": "#4CAF50"
    }
}
