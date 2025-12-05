"""
Şifre Kırılma Süresi Hesaplayıcı
"""

import math
from dataclasses import dataclass
from typing import Dict

@dataclass
class CrackTimeResult:
    """Kırılma süresi sonuçları."""
    total_combinations: int
    entropy_bits: float
    times: Dict[str, str]
    vulnerability_level: str


class CrackTimeCalculator:
    """Şifre kırılma süresini hesaplayan sınıf."""
    
    ATTACK_SPEEDS = {
        "Online (Korumalı)": 10,
        "Online (Korumasız)": 1_000,
        "Offline (Güçlü Hash)": 10_000,
        "Offline (Zayıf Hash)": 10_000_000_000,
        "GPU Saldırısı": 100_000_000_000,
        "Süper Bilgisayar": 1_000_000_000_000
    }
    
    def calculate(self, password: str, entropy: float = None) -> CrackTimeResult:
        if not password:
            return CrackTimeResult(0, 0, {k: "Anında" for k in self.ATTACK_SPEEDS}, "Kritik")
        
        charset_size = self._get_charset_size(password)
        total_combinations = charset_size ** len(password)
        
        if entropy is None:
            entropy = math.log2(charset_size) * len(password) if charset_size > 0 else 0
        
        times = {}
        for attack_name, speed in self.ATTACK_SPEEDS.items():
            seconds = total_combinations / (2 * speed)
            times[attack_name] = self._format_time(seconds)
        
        vulnerability = self._get_vulnerability_level(entropy)
        
        return CrackTimeResult(total_combinations, entropy, times, vulnerability)
    
    def _get_charset_size(self, password: str) -> int:
        size = 0
        if any(c.islower() for c in password): size += 26
        if any(c.isupper() for c in password): size += 26
        if any(c.isdigit() for c in password): size += 10
        if any(not c.isalnum() for c in password): size += 32
        return size if size > 0 else 26
    
    def _format_time(self, seconds: float) -> str:
        if seconds < 0.001: return "Anında"
        elif seconds < 1: return f"{seconds*1000:.0f} ms"
        elif seconds < 60: return f"{seconds:.1f} saniye"
        elif seconds < 3600: return f"{seconds/60:.1f} dakika"
        elif seconds < 86400: return f"{seconds/3600:.1f} saat"
        elif seconds < 2592000: return f"{seconds/86400:.1f} gün"
        elif seconds < 31536000: return f"{seconds/2592000:.1f} ay"
        elif seconds < 31536000 * 1000: return f"{seconds/31536000:.0f} yıl"
        elif seconds < 31536000 * 1e6: return f"{seconds/(31536000*1000):.0f} bin yıl"
        elif seconds < 31536000 * 1e9: return f"{seconds/(31536000*1e6):.0f} milyon yıl"
        elif seconds < 31536000 * 1e12: return f"{seconds/(31536000*1e9):.0f} milyar yıl"
        else: return "Evrenin ömründen uzun"
    
    def _get_vulnerability_level(self, entropy: float) -> str:
        if entropy < 28: return "Kritik - Anında kırılabilir"
        elif entropy < 36: return "Çok Yüksek - Dakikalar içinde"
        elif entropy < 50: return "Yüksek - Saatler içinde"
        elif entropy < 60: return "Orta - Günler sürebilir"
        elif entropy < 80: return "Düşük - Yıllar sürebilir"
        else: return "Çok Düşük - Pratik olarak kırılamaz"
