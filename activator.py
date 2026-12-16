import os
import winreg
from datetime import datetime
from config import SOFTWARE_PATHS, LOG_FILE
from key_generator import KeyGenerator

class Activator:
    def __init__(self, callback):
        self.callback = callback
        self.log_file = LOG_FILE
        self.key_gen = KeyGenerator()
    
    def log(self, message):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        try:
            with open(self.log_file, "a", encoding="utf-8") as f:
                f.write(f"[{timestamp}] {message}\n")
        except:
            pass
        if self.callback:
            self.callback(message)
    
    def find_installation(self, software):
        self.callback("Поиск установки ПО...")
        for path in SOFTWARE_PATHS.get(software, []):
            if os.path.exists(path):
                return path
        return None
    
    def generate_license_file(self, software, version, target_path):
        """Генерация файла лицензии"""
        self.callback("Генерация файла лицензии...")
        
        key = self.key_gen.get_key(software, version)
        
        # Для КОМПАСа создаём папку License, если её нет
        if software == "compass":
            license_dir = os.path.join(target_path, "License")
            if not os.path.exists(license_dir):
                try:
                    os.makedirs(license_dir)
                    self.log(f"Создана папка License: {license_dir}")
                except Exception as e:
                    return False, f"Ошибка создания папки: {str(e)}", None
            license_filename = "COMPAS3D.LIC"
            license_content = f"""[COMPAS-3D License File]
Product={software.upper()}
Version={version}
Key={key}
Activated={datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
Expiry=Perpetual
User=Administrator
Type=Network
Modules=All
"""
        else:
            license_dir = target_path
            license_filename = "license.dat"
            license_content = f"""[License]
Product={software.upper()}
Version={version}
Key={key}
Activated={datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
Expiry=Perpetual
User=Administrator
"""
        
        license_file = os.path.join(license_dir, license_filename)
        try:
            with open(license_file, "w", encoding="utf-8") as f:
                f.write(license_content)
            self.log(f"Файл лицензии создан: {license_file}")
            return True, key, license_file
        except Exception as e:
            return False, f"Ошибка создания файла: {str(e)}", None
    
    def write_registry(self, software, version, key):
        self.callback("Запись в реестр...")
        try:
            # Исправленный путь для КОМПАСа (HKLM вместо HKCU)
            if software == "compass":
                # Путь зависит от версии, но попробуем общий
                key_path = f"SOFTWARE\\Ascon\\Kompas-3D\\{version}\\License"
            else:
                key_path = f"SOFTWARE\\{software}\\Activation"
            
            # Используем HKEY_LOCAL_MACHINE для глобальной активации
            reg_key = winreg.CreateKey(winreg.HKEY_LOCAL_MACHINE, key_path)
            winreg.SetValueEx(reg_key, "LicenseStatus", 0, winreg.REG_SZ, "Activated")
            winreg.SetValueEx(reg_key, "LicenseKey", 0, winreg.REG_SZ, key)
            winreg.SetValueEx(reg_key, "Version", 0, winreg.REG_SZ, version)
            winreg.SetValueEx(reg_key, "ActivationDate", 0, winreg.REG_SZ, datetime.now().strftime("%Y-%m-%d"))
            winreg.SetValueEx(reg_key, "ExpiryDate", 0, winreg.REG_SZ, "Perpetual")
            winreg.CloseKey(reg_key)
            return True, "Реестр обновлен (HKLM)"
        except Exception as e:
            return False, f"Ошибка реестра: {str(e)}"
    
    def activate(self, software, version, custom_path=None):
        self.log(f"Начало активации: {software} {version}")
        
        if custom_path and os.path.exists(custom_path):
            install_path = custom_path
            self.log(f"Использован пользовательский путь: {install_path}")
        else:
            install_path = self.find_installation(software)
            if not install_path:
                return False, f"Программа {software} не найдена. Введите путь вручную.", None, None
        
        success, result, license_path = self.generate_license_file(software, version, install_path)
        if not success:
            return False, result, None, None
        
        key = result
        success, msg = self.write_registry(software, version, key)
        if not success:
            return False, msg, key, license_path
        
        self.callback("Активация завершена!")
        return True, f"Лицензия активирована. Файл создан: {license_path}", key, license_path
