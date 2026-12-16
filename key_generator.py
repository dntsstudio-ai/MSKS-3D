import random
import string
import hashlib
from datetime import datetime

class KeyGenerator:
    def __init__(self):
        self.license_keys = {
            "mastercam": {
                "2018": ["MCAM-2018-A1B2-C3D4-E5F6", "MCAM-2018-G7H8-I9J0-K1L2"],
                "2019": ["MCAM-2019-M3N4-O5P6-Q7R8", "MCAM-2019-S9T0-U1V2-W3X4"],
                "2020": ["MCAM-2020-Y5Z6-A7B8-C9D0", "MCAM-2020-E1F2-G3H4-I5J6"],
                "2021": ["MCAM-2021-K7L8-M9N0-O1P2", "MCAM-2021-Q3R4-S5T6-U7V8"],
                "2022": ["MCAM-2022-W9X0-Y1Z2-A3B4", "MCAM-2022-C5D6-E7F8-G9H0"],
                "2023": ["MCAM-2023-I1J2-K3L4-M5N6", "MCAM-2023-O7P8-Q9R0-S1T2"],
                "2024": ["MCAM-2024-U3V4-W5X6-Y7Z8", "MCAM-2024-A9B0-C1D2-E3F4"],
                "2025": ["MCAM-2025-G5H6-I7J8-K9L0", "MCAM-2025-M1N2-O3P4-Q5R6"],
                "2026": ["MCAM-2026-S7T8-U9V0-W1X2", "MCAM-2026-Y3Z4-A5B6-C7D8"],
                "2027": ["MCAM-2027-E9F0-G1H2-I3J4", "MCAM-2027-K5L6-M7N8-O9P0"],
                "2028": ["MCAM-2028-Q1R2-S3T4-U5V6", "MCAM-2028-W7X8-Y9Z0-A1B2"]
            },
            "compass": {
                "V21": ["COMP-V21-G3Q9-R5S8-T0V1", "COMP-V21-H4R0-S6T9-U1W2"],
                "V22": ["COMP-V22-I5S1-T7U0-V2X3", "COMP-V22-J6T2-U8V1-W3Y4"],
                "V23": ["COMP-V23-K7U3-V9W2-X4Z5", "COMP-V23-L8V4-W0X3-Y5A6"]
            }
        }
    
    def generate_key(self, software, version):
        base = f"{software}_{version}_{datetime.now().strftime('%Y%m%d')}"
        hash_val = hashlib.sha256(base.encode()).hexdigest()[:16].upper()
        parts = [hash_val[i:i+4] for i in range(0, 16, 4)]
        return "-".join(parts)
    
    def get_key(self, software, version):
        if software in self.license_keys and version in self.license_keys[software]:
            return random.choice(self.license_keys[software][version])
        return self.generate_key(software, version)
    
    def validate_key(self, key):
        if len(key) != 23:
            return False
        parts = key.split("-")
        if len(parts) != 4:
            return False
        for part in parts:
            if len(part) != 4:
                return False
        return True
