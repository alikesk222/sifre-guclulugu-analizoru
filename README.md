# 🔐 Şifre Güçlülüğü Analizörü

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg)

**Şifrelerinizin ne kadar güvenli olduğunu öğrenin!**

[Özellikler](#-özellikler) •
[Kurulum](#-kurulum) •
[Kullanım](#-kullanım) •
[Ekran Görüntüleri](#-ekran-görüntüleri) •
[Katkıda Bulunma](#-katkıda-bulunma)

</div>

---

## 📖 Hakkında

Şifre Güçlülüğü Analizörü, şifrelerinizin güvenliğini kapsamlı bir şekilde analiz eden modern bir Python uygulamasıdır. Gerçek zamanlı analiz, kırılma süresi hesaplama ve akıllı öneriler ile şifrelerinizi güçlendirmenize yardımcı olur.

## ✨ Özellikler

- 🔍 **Gerçek Zamanlı Analiz** - Şifrenizi yazarken anında sonuç
- 📊 **Detaylı Güçlülük Skoru** - 0-100 arası puanlama sistemi
- ⏱️ **Kırılma Süresi Tahmini** - Farklı saldırı senaryolarına göre
- 🎨 **Modern Arayüz** - Koyu tema, renk kodlu göstergeler
- 📝 **Karakter Analizi** - Büyük/küçük harf, rakam, özel karakter kontrolü
- ⚠️ **Yaygın Şifre Kontrolü** - 200+ yaygın şifre veritabanı
- 💡 **Akıllı Öneriler** - Şifrenizi güçlendirmek için ipuçları
- 🔢 **Entropi Hesaplama** - Bit cinsinden güvenlik ölçümü

## 🛡️ Güvenlik Kontrolleri

| Kontrol | Açıklama |
|---------|----------|
| Uzunluk | Minimum 8, önerilen 12+ karakter |
| Karakter Çeşitliliği | Büyük/küçük harf, rakam, sembol |
| Yaygın Şifreler | RockYou ve diğer sızıntılardan derlenen liste |
| Ardışık Karakterler | abc, 123, qwerty gibi diziler |
| Tekrarlayan Karakterler | aaa, 111 gibi tekrarlar |

## 📦 Kurulum

### Gereksinimler

- Python 3.8 veya üzeri
- Tkinter (Python ile birlikte gelir)

### Adımlar

```bash
# Depoyu klonlayın
git clone https://github.com/kullaniciadi/sifre-guclulugu-analizoru.git

# Dizine gidin
cd sifre-guclulugu-analizoru

# Uygulamayı çalıştırın
python main.py
```

## 🚀 Kullanım

1. Uygulamayı başlatın: `python main.py`
2. Şifre alanına analiz etmek istediğiniz şifreyi girin
3. Gerçek zamanlı olarak sonuçları görün:
   - **Detaylar** sekmesi: Karakter analizi ve güvenlik kontrolleri
   - **Kırılma Süresi** sekmesi: Farklı saldırı senaryolarına göre süreler
   - **Öneriler** sekmesi: Şifrenizi güçlendirmek için ipuçları

### Komut Satırı (Opsiyonel)

```python
from src.analyzer import PasswordAnalyzer

analyzer = PasswordAnalyzer()
result = analyzer.analyze("MyP@ssw0rd123")

print(f"Skor: {result.score}/100")
print(f"Güçlülük: {result.strength}")
print(f"Entropi: {result.entropy} bit")
```

## 📸 Ekran Görüntüleri

### Ana Ekran
Modern koyu tema ile şık tasarım. Şifrenizi yazarken güçlülük barı gerçek zamanlı olarak güncellenir.

### Kırılma Süresi Analizi
Farklı saldırı senaryolarına göre tahmini kırılma süreleri:
- Online saldırılar (korumalı/korumasız)
- Offline saldırılar (güçlü/zayıf hash)
- GPU saldırıları
- Süper bilgisayar senaryoları

## 🔬 Nasıl Çalışır?

### Entropi Hesaplama
```
Entropi = log₂(karakter_seti_boyutu) × şifre_uzunluğu
```

### Güçlülük Skoru
- **Uzunluk puanı** (max 30 puan)
- **Karakter çeşitliliği** (max 25 puan)
- **Entropi puanı** (max 25 puan)
- **Benzersizlik bonusu** (max 10 puan)
- **Ceza puanları** (yaygın şifre, ardışık karakterler, vb.)

### Kırılma Süresi
Toplam kombinasyon sayısı ve saldırı hızına göre hesaplanır:
```
Süre = Kombinasyonlar / (2 × Saldırı_Hızı)
```

## 📁 Proje Yapısı

```
şifre güçlülüğü analizörü/
├── src/
│   ├── __init__.py
│   ├── analyzer.py        # Şifre analiz motoru
│   ├── crack_time.py      # Kırılma süresi hesaplayıcı
│   ├── common_passwords.py # Yaygın şifre veritabanı
│   └── gui.py             # Tkinter GUI
├── tests/
│   └── test_analyzer.py   # Unit testler
├── main.py                # Ana giriş noktası
├── requirements.txt
├── README.md
└── LICENSE
```

## 🧪 Testler

```bash
# Tüm testleri çalıştır
python -m pytest tests/ -v

# Veya unittest ile
python -m unittest discover tests/
```

## 🤝 Katkıda Bulunma

Katkılarınızı bekliyoruz! 

1. Fork edin
2. Feature branch oluşturun (`git checkout -b feature/YeniOzellik`)
3. Değişikliklerinizi commit edin (`git commit -m 'Yeni özellik eklendi'`)
4. Branch'e push edin (`git push origin feature/YeniOzellik`)
5. Pull Request açın

## 📄 Lisans

Bu proje MIT lisansı altında lisanslanmıştır. Detaylar için [LICENSE](LICENSE) dosyasına bakın.

## 👨‍💻 Geliştirici

Sorularınız veya önerileriniz için issue açabilirsiniz.

---

<div align="center">

**⭐ Projeyi beğendiyseniz yıldız vermeyi unutmayın!**

</div>
