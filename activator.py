import os
import shutil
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
                self.log(f"Найдена установка: {path}")
                return path
        if software == "mastercam":
            try:
                key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\CNC Software\Mastercam")
                for i in range(100):
                    try:
                        name = winreg.EnumKey(key, i)
                        version_path = os.path.join(r"C:\Program Files\CNC Software", name)
                        if os.path.exists(version_path):
                            self.log(f"Найдена установка через реестр: {version_path}")
                            return version_path
                    except:
                        break
                winreg.CloseKey(key)
            except:
                pass
        return None
    
    def apply_patches(self, software, version, target_path):
        self.callback("Проверка патчей...")
        import sys
        if getattr(sys, 'frozen', False):
            base_dir = sys._MEIPASS
        else:
            base_dir = os.path.dirname(os.path.abspath(__file__))
        
        patches_dir = os.path.join(base_dir, "patches", software, version)
        
        if os.path.exists(patches_dir):
            self.log(f"Применяю патчи из: {patches_dir}")
            for file in os.listdir(patches_dir):
                src = os.path.join(patches_dir, file)
                dst = os.path.join(target_path, file)
                try:
                    if os.path.exists(dst):
                        shutil.copy2(dst, dst + ".bak")
                    shutil.copy2(src, dst)
                    self.log(f"Файл заменен: {dst}")
                except Exception as e:
                    self.log(f"Ошибка замены {dst}: {str(e)}")
            return True
        else:
            self.log(f"Патчи не найдены: {patches_dir}")
            return False
    
    def create_license(self, software, version, target_path):
        self.callback("Создание файла лицензии...")
        
        key = self.key_gen.get_key(software, version)
        
        if software == "compass":
            license_dir = os.path.join(target_path, "License")
            if not os.path.exists(license_dir):
                os.makedirs(license_dir)
            license_file = os.path.join(license_dir, "COMPAS3D.LIC")
            content = f"""[COMPAS-3D License File]
Product=COMPASS-3D
Version={version}
Key={key}
Activated={datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
Expiry=Perpetual
User=Administrator
Type=Network
Modules=All
"""
        else:
            license_file = os.path.join(target_path, "license.dat")
            content = f"""[License]
Product=MASTERCAM
Version={version}
Key={key}
Activated={datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
Expiry=Perpetual
User=Administrator
"""
        
        try:
            with open(license_file, "w", encoding="utf-8") as f:
                f.write(content)
            self.log(f"Лицензия создана: {license_file}")
            return True, key, license_file
        except Exception as e:
            self.log(f"Ошибка создания лицензии: {str(e)}")
            return False, None, None
    
    def write_registry(self, software, version, key):
        self.callback("Запись в реестр...")
        try:
            if software == "compass":
                reg_path = f"SOFTWARE\\Ascon\\Kompas-3D\\{version}\\License"
            else:
                reg_path = f"SOFTWARE\\CNC Software\\Mastercam {version}\\License"
            
            key_obj = winreg.CreateKey(winreg.HKEY_LOCAL_MACHINE, reg_path)
            winreg.SetValueEx(key_obj, "LicenseStatus", 0, winreg.REG_SZ, "Activated")
            winreg.SetValueEx(key_obj, "LicenseKey", 0, winreg.REG_SZ, key)
            winreg.SetValueEx(key_obj, "Version", 0, winreg.REG_SZ, version)
            winreg.SetValueEx(key_obj, "ActivationDate", 0, winreg.REG_SZ, datetime.now().strftime("%Y-%m-%d"))
            winreg.SetValueEx(key_obj, "ExpiryDate", 0, winreg.REG_SZ, "Perpetual")
            winreg.CloseKey(key_obj)
            self.log("Реестр обновлен")
            return True
        except Exception as e:
            self.log(f"Ошибка реестра: {str(e)}")
            return False
    
    def activate(self, software, version, custom_path=None):
        self.log(f"Начало активации: {software} {version}")
        
        if custom_path and os.path.exists(custom_path):
            install_path = custom_path
            self.log(f"Использован пользовательский путь: {install_path}")
        else:
            install_path = self.find_installation(software)
            if not install_path:
                return False, f"Программа {software} не найдена. Введите путь вручную.", None, None
        
        self.apply_patches(software, version, install_path)
        
        success, key, license_path = self.create_license(software, version, install_path)
        if not success:
            return False, "Ошибка создания файла лицензии.", None, None
        
        self.write_registry(software, version, key)
        
        self.callback("Активация завершена!")
        return True, f"Лицензия активирована. Файл создан: {license_path}", key, license_path
