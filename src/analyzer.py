"""
Şifre Güçlülüğü Analiz Motoru
Password Strength Analysis Engine

Bu modül şifrelerin güçlülüğünü analiz eder ve detaylı raporlar üretir.
"""

import re
import math
import string
from dataclasses import dataclass
from typing import List, Tuple
from .common_passwords import is_common_password, COMMON_PATTERNS


@dataclass
class AnalysisResult:
    """Şifre analiz sonuçlarını tutan veri sınıfı."""
    password: str
    score: int  # 0-100 arası puan
    strength: str  # Çok Zayıf, Zayıf, Orta, Güçlü, Çok Güçlü
    entropy: float  # Bit cinsinden entropi
    length: int
    has_lowercase: bool
    has_uppercase: bool
    has_digits: bool
    has_special: bool
    is_common: bool
    has_sequential: bool
    has_repeated: bool
    warnings: List[str]
    suggestions: List[str]
    character_diversity: int  # Kullanılan karakter seti sayısı (1-4)
    unique_chars: int  # Benzersiz karakter sayısı


class PasswordAnalyzer:
    """Şifre güçlülüğünü analiz eden ana sınıf."""
    
    # Karakter setleri
    LOWERCASE = set(string.ascii_lowercase)
    UPPERCASE = set(string.ascii_uppercase)
    DIGITS = set(string.digits)
    SPECIAL = set(string.punctuation)
    
    # Ardışık karakterler
    SEQUENTIAL_CHARS = [
        "abcdefghijklmnopqrstuvwxyz",
        "qwertyuiop", "asdfghjkl", "zxcvbnm",
        "0123456789",
        "!@#$%^&*()"
    ]
    
    def __init__(self):
        self.min_length = 8
        self.recommended_length = 12
        self.strong_length = 16
    
    def analyze(self, password: str) -> AnalysisResult:
        """
        Şifreyi analiz eder ve detaylı sonuç döndürür.
        
        Args:
            password: Analiz edilecek şifre
            
        Returns:
            AnalysisResult: Analiz sonuçları
        """
        if not password:
            return self._empty_result()
        
        # Temel analizler
        length = len(password)
        has_lower = self._has_lowercase(password)
        has_upper = self._has_uppercase(password)
        has_digit = self._has_digits(password)
        has_special = self._has_special(password)
        is_common = is_common_password(password)
        has_sequential = self._has_sequential(password)
        has_repeated = self._has_repeated(password)
        
        # Karakter çeşitliliği
        diversity = sum([has_lower, has_upper, has_digit, has_special])
        unique_chars = len(set(password))
        
        # Entropi hesaplama
        entropy = self._calculate_entropy(password)
        
        # Skor hesaplama
        score = self._calculate_score(
            length, diversity, entropy, is_common, 
            has_sequential, has_repeated, unique_chars
        )
        
        # Güçlülük seviyesi
        strength = self._get_strength_level(score)
        
        # Uyarılar ve öneriler
        warnings = self._generate_warnings(
            length, has_lower, has_upper, has_digit, has_special,
            is_common, has_sequential, has_repeated
        )
        suggestions = self._generate_suggestions(
            length, has_lower, has_upper, has_digit, has_special,
            is_common, has_sequential, has_repeated, score
        )
        
        return AnalysisResult(
            password=password,
            score=score,
            strength=strength,
            entropy=entropy,
            length=length,
            has_lowercase=has_lower,
            has_uppercase=has_upper,
            has_digits=has_digit,
            has_special=has_special,
            is_common=is_common,
            has_sequential=has_sequential,
            has_repeated=has_repeated,
            warnings=warnings,
            suggestions=suggestions,
            character_diversity=diversity,
            unique_chars=unique_chars
        )
    
    def _empty_result(self) -> AnalysisResult:
        """Boş şifre için sonuç döndürür."""
        return AnalysisResult(
            password="",
            score=0,
            strength="Yok",
            entropy=0.0,
            length=0,
            has_lowercase=False,
            has_uppercase=False,
            has_digits=False,
            has_special=False,
            is_common=False,
            has_sequential=False,
            has_repeated=False,
            warnings=["Şifre girilmedi"],
            suggestions=["Lütfen bir şifre girin"],
            character_diversity=0,
            unique_chars=0
        )
    
    def _has_lowercase(self, password: str) -> bool:
        """Şifrede küçük harf var mı kontrol eder."""
        return bool(set(password) & self.LOWERCASE)
    
    def _has_uppercase(self, password: str) -> bool:
        """Şifrede büyük harf var mı kontrol eder."""
        return bool(set(password) & self.UPPERCASE)
    
    def _has_digits(self, password: str) -> bool:
        """Şifrede rakam var mı kontrol eder."""
        return bool(set(password) & self.DIGITS)
    
    def _has_special(self, password: str) -> bool:
        """Şifrede özel karakter var mı kontrol eder."""
        return bool(set(password) & self.SPECIAL)
    
    def _has_sequential(self, password: str, min_seq: int = 3) -> bool:
        """Şifrede ardışık karakterler var mı kontrol eder."""
        lower_pwd = password.lower()
        
        for seq in self.SEQUENTIAL_CHARS:
            for i in range(len(seq) - min_seq + 1):
                if seq[i:i+min_seq] in lower_pwd:
                    return True
                # Ters sıra da kontrol
                if seq[i:i+min_seq][::-1] in lower_pwd:
                    return True
        return False
    
    def _has_repeated(self, password: str, min_repeat: int = 3) -> bool:
        """Şifrede tekrarlayan karakterler var mı kontrol eder."""
        for i in range(len(password) - min_repeat + 1):
            if len(set(password[i:i+min_repeat])) == 1:
                return True
        return False
    
    def _calculate_entropy(self, password: str) -> float:
        """
        Şifrenin entropisini bit cinsinden hesaplar.
        Entropi = log2(karakter_seti_boyutu) * şifre_uzunluğu
        """
        if not password:
            return 0.0
        
        charset_size = 0
        
        if self._has_lowercase(password):
            charset_size += 26
        if self._has_uppercase(password):
            charset_size += 26
        if self._has_digits(password):
            charset_size += 10
        if self._has_special(password):
            charset_size += 32
        
        if charset_size == 0:
            charset_size = 26  # Varsayılan
        
        entropy = math.log2(charset_size) * len(password)
        return round(entropy, 2)
    
    def _calculate_score(self, length: int, diversity: int, entropy: float,
                         is_common: bool, has_sequential: bool, 
                         has_repeated: bool, unique_chars: int) -> int:
        """0-100 arası güçlülük skoru hesaplar."""
        score = 0
        
        # Uzunluk puanı (max 30)
        if length >= 16:
            score += 30
        elif length >= 12:
            score += 25
        elif length >= 10:
            score += 20
        elif length >= 8:
            score += 15
        elif length >= 6:
            score += 10
        else:
            score += length * 1.5
        
        # Karakter çeşitliliği puanı (max 25)
        score += diversity * 6.25
        
        # Entropi puanı (max 25)
        entropy_score = min(entropy / 3, 25)
        score += entropy_score
        
        # Benzersiz karakter oranı puanı (max 10)
        if length > 0:
            unique_ratio = unique_chars / length
            score += unique_ratio * 10
        
        # Bonus puanlar (max 10)
        if length >= 12 and diversity >= 3:
            score += 5
        if length >= 16 and diversity == 4:
            score += 5
        
        # Ceza puanları
        if is_common:
            score -= 40
        if has_sequential:
            score -= 15
        if has_repeated:
            score -= 10
        
        # Sınırla
        return max(0, min(100, int(score)))
    
    def _get_strength_level(self, score: int) -> str:
        """Skora göre güçlülük seviyesini döndürür."""
        if score >= 80:
            return "Çok Güçlü"
        elif score >= 60:
            return "Güçlü"
        elif score >= 40:
            return "Orta"
        elif score >= 20:
            return "Zayıf"
        else:
            return "Çok Zayıf"
    
    def _generate_warnings(self, length: int, has_lower: bool, has_upper: bool,
                           has_digit: bool, has_special: bool, is_common: bool,
                           has_sequential: bool, has_repeated: bool) -> List[str]:
        """Şifre için uyarı mesajları oluşturur."""
        warnings = []
        
        if is_common:
            warnings.append("⚠️ Bu şifre çok yaygın kullanılıyor ve kolayca tahmin edilebilir!")
        
        if length < 8:
            warnings.append(f"⚠️ Şifre çok kısa ({length} karakter). En az 8 karakter önerilir.")
        
        if has_sequential:
            warnings.append("⚠️ Ardışık karakterler tespit edildi (abc, 123, qwerty gibi).")
        
        if has_repeated:
            warnings.append("⚠️ Tekrarlayan karakterler tespit edildi (aaa, 111 gibi).")
        
        if not has_lower:
            warnings.append("⚠️ Küçük harf kullanılmamış.")
        
        if not has_upper:
            warnings.append("⚠️ Büyük harf kullanılmamış.")
        
        if not has_digit:
            warnings.append("⚠️ Rakam kullanılmamış.")
        
        if not has_special:
            warnings.append("⚠️ Özel karakter kullanılmamış (!@#$%^&* gibi).")
        
        return warnings
    
    def _generate_suggestions(self, length: int, has_lower: bool, has_upper: bool,
                              has_digit: bool, has_special: bool, is_common: bool,
                              has_sequential: bool, has_repeated: bool, score: int) -> List[str]:
        """Şifre iyileştirme önerileri oluşturur."""
        suggestions = []
        
        if is_common:
            suggestions.append("💡 Tamamen farklı, kişisel olmayan bir şifre seçin.")
        
        if length < 12:
            suggestions.append("💡 Şifreyi en az 12 karakter uzunluğuna çıkarın.")
        
        if not has_upper and has_lower:
            suggestions.append("💡 Bazı harfleri büyük harfe çevirin.")
        
        if not has_lower and has_upper:
            suggestions.append("💡 Bazı harfleri küçük harfe çevirin.")
        
        if not has_digit:
            suggestions.append("💡 Şifreye rakamlar ekleyin.")
        
        if not has_special:
            suggestions.append("💡 Özel karakterler ekleyin: !@#$%^&*()_+-=")
        
        if has_sequential:
            suggestions.append("💡 Ardışık karakter dizilerini kaldırın.")
        
        if has_repeated:
            suggestions.append("💡 Tekrarlayan karakterleri değiştirin.")
        
        if score >= 80:
            suggestions.append("✅ Şifreniz güçlü! Güvenli bir şekilde saklayın.")
        elif score >= 60:
            suggestions.append("💡 Birkaç iyileştirme ile şifrenizi daha güçlü yapabilirsiniz.")
        
        if not suggestions:
            suggestions.append("💡 Hatırlaması kolay ama tahmin edilmesi zor bir parola cümlesi deneyin.")
        
        return suggestions
