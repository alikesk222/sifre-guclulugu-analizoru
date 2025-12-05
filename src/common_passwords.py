# En yaygın kullanılan şifreler listesi
# RockYou ve diğer veri ihlallerinden derlenen en popüler şifreler

COMMON_PASSWORDS = {
    # En yaygın 100 şifre
    "123456", "password", "123456789", "12345678", "12345", "1234567", "1234567890",
    "qwerty", "abc123", "111111", "123123", "admin", "letmein", "welcome", "monkey",
    "dragon", "master", "login", "princess", "solo", "qwerty123", "starwars",
    "121212", "654321", "password1", "password123", "admin123", "root", "toor",
    "pass", "test", "guest", "master123", "changeme", "123qwe", "zxcvbnm", "asdfgh",
    "1q2w3e", "1q2w3e4r", "1q2w3e4r5t", "qwertyuiop", "asdfghjkl", "zxcvbnm123",
    "iloveyou", "trustno1", "sunshine", "football", "baseball", "soccer", "hockey",
    "batman", "superman", "spider", "michael", "jennifer", "thomas", "charlie",
    "jessica", "ashley", "daniel", "andrew", "joshua", "matthew", "george",
    "computer", "internet", "samsung", "google", "facebook", "twitter", "linkedin",
    "amazon", "apple", "microsoft", "windows", "linux", "ubuntu", "android",
    "secret", "shadow", "password2", "password12", "passw0rd", "p@ssword", "p@ssw0rd",
    "qwerty1", "qwerty12", "qwerty12345", "asdf1234", "1234qwer", "qwer1234",
    "summer", "winter", "spring", "hello", "hello123", "welcome1", "welcome123",
    "letmein1", "access", "mustang", "killer", "jordan", "pepper", "yankees",
    "rangers", "cowboys", "eagles", "steelers", "packers", "patriots", "chelsea",
    
    # Türkçe yaygın şifreler
    "sifre", "şifre", "sifre123", "şifre123", "parola", "parola123", "turkiye",
    "türkiye", "istanbul", "ankara", "izmir", "galatasaray", "fenerbahce", "fenerbahçe",
    "besiktas", "beşiktaş", "trabzonspor", "merhaba", "merhaba123", "selam",
    "benimsifrm", "sifremi", "123456a", "a123456", "ali", "veli", "ahmet", "mehmet",
    "mustafa", "ayse", "ayşe", "fatma", "zeynep", "elif", "aslan", "kartal",
    
    # Klavye desenleri
    "1234567891", "0987654321", "qwertyui", "asdfghjk", "zxcvbnmn", "1qaz2wsx",
    "2wsx3edc", "3edc4rfv", "qazwsx", "wsxedc", "edcrfv", "rfvtgb", "tgbyhn",
    "yhnujm", "0p9o8i7u", "7u8i9o0p", "poiuytrewq", "lkjhgfdsa", "mnbvcxz",
    
    # Sayı kombinasyonları
    "000000", "111111", "222222", "333333", "444444", "555555", "666666", "777777",
    "888888", "999999", "101010", "123321", "112233", "121212", "131313", "141414",
    "151515", "161616", "171717", "181818", "191919", "202020", "212121", "232323",
    "696969", "112211", "123123123", "321321", "159753", "357159", "147258369",
    
    # Tarihler
    "2000", "2001", "2002", "2003", "2004", "2005", "2006", "2007", "2008", "2009",
    "2010", "2011", "2012", "2013", "2014", "2015", "2016", "2017", "2018", "2019",
    "2020", "2021", "2022", "2023", "2024", "2025", "1990", "1991", "1992", "1993",
    "1994", "1995", "1996", "1997", "1998", "1999", "01012000", "01011990",
    
    # Yaygın kelime kombinasyonları
    "loveyou", "iloveu", "love123", "baby", "angel", "princess1", "prince",
    "diamond", "golden", "silver", "bronze", "cookie", "chocolate", "coffee",
    "music", "movie", "gamer", "gaming", "player", "ninja", "pirate", "wizard"
}

# Şifre kalıpları (regex benzeri kontrol için)
COMMON_PATTERNS = [
    r"^[0-9]+$",           # Sadece rakamlar
    r"^[a-z]+$",           # Sadece küçük harfler
    r"^[A-Z]+$",           # Sadece büyük harfler
    r"^(.)\1+$",           # Tekrarlayan karakterler (aaaa, 1111)
    r"^(012|123|234|345|456|567|678|789|890)+$",  # Ardışık rakamlar
    r"^(abc|bcd|cde|def|efg|fgh|ghi|hij|ijk|jkl|klm|lmn|mno|nop|opq|pqr|qrs|rst|stu|tuv|uvw|vwx|wxy|xyz)+$",  # Ardışık harfler
]

def is_common_password(password: str) -> bool:
    """Şifrenin yaygın şifreler listesinde olup olmadığını kontrol eder."""
    return password.lower() in COMMON_PASSWORDS

def get_common_password_count() -> int:
    """Yaygın şifre listesindeki toplam şifre sayısını döndürür."""
    return len(COMMON_PASSWORDS)
