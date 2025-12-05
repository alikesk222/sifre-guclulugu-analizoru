#!/usr/bin/env python3
"""
Şifre Güçlülüğü Analizörü
Password Strength Analyzer

Modern ve kullanıcı dostu şifre güçlülüğü analiz uygulaması.
"""

import sys
import os

# Proje kök dizinini path'e ekle
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.gui import ModernPasswordAnalyzerGUI


def main():
    """Ana uygulama giriş noktası."""
    print("🔐 Şifre Güçlülüğü Analizörü başlatılıyor...")
    app = ModernPasswordAnalyzerGUI()
    app.run()


if __name__ == "__main__":
    main()
