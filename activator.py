import os
import shutil
import winreg
from datetime import datetime
from config import SOFTWARE_PATHS, PATCHES_DIR, LOG_FILE

class Activator:
    def __init__(self, callback):
        self.callback = callback
        self.log_file = LOG_FILE
    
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
    
    def apply_patch(self, software, version, target_path):
        self.callback("Применение патча...")
        patch_source = os.path.join(PATCHES_DIR, software, version)
        
        if not os.path.exists(patch_source):
            return False, f"Патч для {software} {version} не найден внутри программы"
        
        # Создаем временную папку для извлечения (если exe)
        import tempfile
        temp_extract_dir = tempfile.mkdtemp()
        
        try:
            # Копируем файлы из встроенной папки в temp
            for file in os.listdir(patch_source):
                src = os.path.join(patch_source, file)
                temp_dst = os.path.join(temp_extract_dir, file)
                shutil.copy2(src, temp_dst)
            
            # Копируем из temp в целевую папку программы
            for file in os.listdir(temp_extract_dir):
                src = os.path.join(temp_extract_dir, file)
                dst = os.path.join(target_path, file)
                
                if os.path.exists(dst):
                    backup = dst + ".bak"
                    try:
                        shutil.copy2(dst, backup)
                    except:
                        pass
                
                try:
                    shutil.copy2(src, dst)
                    self.log(f"Файл заменен: {dst}")
                except PermissionError:
                    return False, "Файл занят. Закройте программу или перезагрузите ПК."
                except Exception as e:
                    return False, f"Ошибка: {str(e)}"
            
            return True, "Файлы успешно заменены"
        finally:
            # Удаляем temp папку
            shutil.rmtree(temp_extract_dir, ignore_errors=True)
    
    def write_registry(self, software, version):
        self.callback("Запись в реестр...")
        try:
            key_path = f"SOFTWARE\\{software}\\Activation"
            key = winreg.CreateKey(winreg.HKEY_CURRENT_USER, key_path)
            winreg.SetValueEx(key, "LicenseStatus", 0, winreg.REG_SZ, "Activated")
            winreg.SetValueEx(key, "Version", 0, winreg.REG_SZ, version)
            winreg.SetValueEx(key, "ExpiryDate", 0, winreg.REG_SZ, "Perpetual")
            winreg.CloseKey(key)
            return True, "Реестр обновлен"
        except Exception as e:
            return False, f"Ошибка реестра: {str(e)}"
    
    def activate(self, software, version):
        self.log(f"Начало активации: {software} {version}")
        
        install_path = self.find_installation(software)
        if not install_path:
            return False, f"Программа {software} не найдена на диске"
        
        success, msg = self.apply_patch(software, version, install_path)
        if not success:
            return False, msg
        
        success, msg = self.write_registry(software, version)
        if not success:
            return False, msg
        
        self.callback("Активация завершена!")
        return True, "Лицензия активирована. Перезапустите программу."