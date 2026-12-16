import random
import string
import hashlib
from datetime import datetime

class KeyGenerator:
    def __init__(self):
        self.license_keys = {
            "mastercam": {
                "2026": ["MCAM-2026-A7K3-L9M2-N4P5", "MCAM-2026-B8L4-M0N3-O5Q6"],
                "2027": ["MCAM-2027-C9M5-N1O4-P6R7", "MCAM-2027-D0N6-O2P5-Q7S8"],
                "2028": ["MCAM-2028-E1O7-P3Q6-R8T9", "MCAM-2028-F2P8-Q4R7-S9U0"]
            },
            "compass": {
                "V21": ["COMP-V21-G3Q9-R5S8-T0V1", "COMP-V21-H4R0-S6T9-U1W2"],
                "V22": ["COMP-V22-I5S1-T7U0-V2X3", "COMP-V22-J6T2-U8V1-W3Y4"],
                "V23": ["COMP-V23-K7U3-V9W2-X4Z5", "COMP-V23-L8V4-W0X3-Y5A6"]
            }
        }
    
    def generate_key(self, software, version):
        """Генерация ключа по алгоритму"""
        base = f"{software}_{version}_{datetime.now().strftime('%Y%m%d')}"
        hash_val = hashlib.sha256(base.encode()).hexdigest()[:16].upper()
        
        parts = [hash_val[i:i+4] for i in range(0, 16, 4)]
        return "-".join(parts)
    
    def get_key(self, software, version):
        """Получение ключа для версии"""
        if software in self.license_keys and version in self.license_keys[software]:
            return random.choice(self.license_keys[software][version])
        return self.generate_key(software, version)
    
    def validate_key(self, key):
        """Валидация формата ключа"""
        if len(key) != 23:
            return False
        parts = key.split("-")
        if len(parts) != 4:
            return False
        for part in parts:
            if len(part) != 4:
                return False
        return True
