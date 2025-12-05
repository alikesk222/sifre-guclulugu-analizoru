"""
Şifre Güçlülüğü Analizörü - Modern GUI
"""

import tkinter as tk
from tkinter import ttk, font
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.analyzer import PasswordAnalyzer
from src.crack_time import CrackTimeCalculator


class ModernPasswordAnalyzerGUI:
    """Modern ve şık şifre analiz arayüzü."""
    
    # Renk paleti
    COLORS = {
        'bg_dark': '#1a1a2e',
        'bg_medium': '#16213e',
        'bg_light': '#0f3460',
        'accent': '#e94560',
        'success': '#00d26a',
        'warning': '#ffc107',
        'danger': '#dc3545',
        'text_primary': '#ffffff',
        'text_secondary': '#a0a0a0',
        'input_bg': '#0f3460',
        'card_bg': '#16213e'
    }
    
    STRENGTH_COLORS = {
        'Çok Zayıf': '#dc3545',
        'Zayıf': '#fd7e14',
        'Orta': '#ffc107',
        'Güçlü': '#20c997',
        'Çok Güçlü': '#00d26a',
        'Yok': '#6c757d'
    }
    
    def __init__(self):
        self.analyzer = PasswordAnalyzer()
        self.crack_calc = CrackTimeCalculator()
        self.show_password = False
        
        self.root = tk.Tk()
        self.root.title("🔐 Şifre Güçlülüğü Analizörü")
        self.root.geometry("800x700")
        self.root.configure(bg=self.COLORS['bg_dark'])
        self.root.resizable(True, True)
        self.root.minsize(700, 600)
        
        self._setup_styles()
        self._create_widgets()
        
    def _setup_styles(self):
        """Özel stilleri ayarla."""
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        self.style.configure('Card.TFrame', background=self.COLORS['card_bg'])
        self.style.configure('Dark.TFrame', background=self.COLORS['bg_dark'])
        
        self.style.configure('Title.TLabel',
            background=self.COLORS['bg_dark'],
            foreground=self.COLORS['text_primary'],
            font=('Segoe UI', 24, 'bold'))
        
        self.style.configure('Subtitle.TLabel',
            background=self.COLORS['bg_dark'],
            foreground=self.COLORS['text_secondary'],
            font=('Segoe UI', 11))
        
        self.style.configure('Header.TLabel',
            background=self.COLORS['card_bg'],
            foreground=self.COLORS['text_primary'],
            font=('Segoe UI', 12, 'bold'))
        
        self.style.configure('Info.TLabel',
            background=self.COLORS['card_bg'],
            foreground=self.COLORS['text_secondary'],
            font=('Segoe UI', 10))
        
        self.style.configure('Strength.TLabel',
            background=self.COLORS['card_bg'],
            foreground=self.COLORS['success'],
            font=('Segoe UI', 16, 'bold'))
        
        self.style.configure('Modern.TButton',
            background=self.COLORS['accent'],
            foreground='white',
            font=('Segoe UI', 10),
            padding=(15, 8))
    
    def _create_widgets(self):
        """Arayüz bileşenlerini oluştur."""
        main_frame = ttk.Frame(self.root, style='Dark.TFrame')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=20)
        
        # Başlık
        title_label = ttk.Label(main_frame, text="🔐 Şifre Güçlülüğü Analizörü", style='Title.TLabel')
        title_label.pack(pady=(0, 5))
        
        subtitle = ttk.Label(main_frame, text="Şifrenizin ne kadar güvenli olduğunu öğrenin", style='Subtitle.TLabel')
        subtitle.pack(pady=(0, 20))
        
        # Şifre giriş alanı
        input_frame = tk.Frame(main_frame, bg=self.COLORS['bg_dark'])
        input_frame.pack(fill=tk.X, pady=(0, 15))
        
        self.password_entry = tk.Entry(input_frame,
            font=('Consolas', 14),
            bg=self.COLORS['input_bg'],
            fg=self.COLORS['text_primary'],
            insertbackground=self.COLORS['text_primary'],
            relief='flat',
            show='●')
        self.password_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=12, padx=(0, 10))
        self.password_entry.bind('<KeyRelease>', self._on_password_change)
        
        self.toggle_btn = tk.Button(input_frame,
            text="👁",
            font=('Segoe UI', 12),
            bg=self.COLORS['bg_light'],
            fg=self.COLORS['text_primary'],
            relief='flat',
            cursor='hand2',
            command=self._toggle_password)
        self.toggle_btn.pack(side=tk.RIGHT, ipadx=10, ipady=8)
        
        # Güçlülük barı
        bar_frame = tk.Frame(main_frame, bg=self.COLORS['bg_dark'])
        bar_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.strength_canvas = tk.Canvas(bar_frame, height=12, bg=self.COLORS['bg_medium'], 
                                         highlightthickness=0)
        self.strength_canvas.pack(fill=tk.X)
        
        # Güçlülük etiketi
        self.strength_label = tk.Label(main_frame,
            text="Şifre girin...",
            font=('Segoe UI', 18, 'bold'),
            bg=self.COLORS['bg_dark'],
            fg=self.COLORS['text_secondary'])
        self.strength_label.pack(pady=(5, 15))
        
        # Skor ve entropi
        score_frame = tk.Frame(main_frame, bg=self.COLORS['bg_dark'])
        score_frame.pack(fill=tk.X, pady=(0, 15))
        
        self.score_label = tk.Label(score_frame, text="Skor: -", font=('Segoe UI', 12),
                                    bg=self.COLORS['bg_dark'], fg=self.COLORS['text_secondary'])
        self.score_label.pack(side=tk.LEFT)
        
        self.entropy_label = tk.Label(score_frame, text="Entropi: - bit", font=('Segoe UI', 12),
                                      bg=self.COLORS['bg_dark'], fg=self.COLORS['text_secondary'])
        self.entropy_label.pack(side=tk.RIGHT)
        
        # Notebook (sekmeler)
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Detaylar sekmesi
        details_frame = tk.Frame(self.notebook, bg=self.COLORS['card_bg'])
        self.notebook.add(details_frame, text="  📊 Detaylar  ")
        self._create_details_tab(details_frame)
        
        # Kırılma süresi sekmesi
        crack_frame = tk.Frame(self.notebook, bg=self.COLORS['card_bg'])
        self.notebook.add(crack_frame, text="  ⏱️ Kırılma Süresi  ")
        self._create_crack_tab(crack_frame)
        
        # Öneriler sekmesi
        suggestions_frame = tk.Frame(self.notebook, bg=self.COLORS['card_bg'])
        self.notebook.add(suggestions_frame, text="  💡 Öneriler  ")
        self._create_suggestions_tab(suggestions_frame)
    
    def _create_details_tab(self, parent):
        """Detaylar sekmesi."""
        self.details_text = tk.Text(parent, font=('Consolas', 11),
            bg=self.COLORS['card_bg'], fg=self.COLORS['text_primary'],
            relief='flat', wrap=tk.WORD, padx=15, pady=15)
        self.details_text.pack(fill=tk.BOTH, expand=True)
        self.details_text.insert('1.0', "Şifre girin ve analizi görün...")
        self.details_text.config(state='disabled')
    
    def _create_crack_tab(self, parent):
        """Kırılma süresi sekmesi."""
        self.crack_text = tk.Text(parent, font=('Consolas', 11),
            bg=self.COLORS['card_bg'], fg=self.COLORS['text_primary'],
            relief='flat', wrap=tk.WORD, padx=15, pady=15)
        self.crack_text.pack(fill=tk.BOTH, expand=True)
        self.crack_text.insert('1.0', "Şifre girin ve kırılma süresini görün...")
        self.crack_text.config(state='disabled')
    
    def _create_suggestions_tab(self, parent):
        """Öneriler sekmesi."""
        self.suggestions_text = tk.Text(parent, font=('Segoe UI', 11),
            bg=self.COLORS['card_bg'], fg=self.COLORS['text_primary'],
            relief='flat', wrap=tk.WORD, padx=15, pady=15)
        self.suggestions_text.pack(fill=tk.BOTH, expand=True)
        self.suggestions_text.insert('1.0', "Şifre girin ve önerileri görün...")
        self.suggestions_text.config(state='disabled')
    
    def _toggle_password(self):
        """Şifreyi göster/gizle."""
        self.show_password = not self.show_password
        self.password_entry.config(show='' if self.show_password else '●')
        self.toggle_btn.config(text='🔒' if self.show_password else '👁')
    
    def _on_password_change(self, event=None):
        """Şifre değiştiğinde analizi güncelle."""
        password = self.password_entry.get()
        
        if not password:
            self._reset_display()
            return
        
        # Analiz yap
        result = self.analyzer.analyze(password)
        crack_result = self.crack_calc.calculate(password, result.entropy)
        
        # Güçlülük barını güncelle
        self._update_strength_bar(result.score)
        
        # Güçlülük etiketini güncelle
        color = self.STRENGTH_COLORS.get(result.strength, '#6c757d')
        self.strength_label.config(text=result.strength, fg=color)
        
        # Skor ve entropi
        self.score_label.config(text=f"Skor: {result.score}/100")
        self.entropy_label.config(text=f"Entropi: {result.entropy:.1f} bit")
        
        # Detayları güncelle
        self._update_details(result)
        
        # Kırılma süresini güncelle
        self._update_crack_times(crack_result)
        
        # Önerileri güncelle
        self._update_suggestions(result)
    
    def _update_strength_bar(self, score):
        """Güçlülük barını güncelle."""
        self.strength_canvas.delete('all')
        width = self.strength_canvas.winfo_width()
        
        if width < 10:
            width = 700
        
        # Bar rengi
        if score >= 80:
            color = self.STRENGTH_COLORS['Çok Güçlü']
        elif score >= 60:
            color = self.STRENGTH_COLORS['Güçlü']
        elif score >= 40:
            color = self.STRENGTH_COLORS['Orta']
        elif score >= 20:
            color = self.STRENGTH_COLORS['Zayıf']
        else:
            color = self.STRENGTH_COLORS['Çok Zayıf']
        
        fill_width = (score / 100) * width
        self.strength_canvas.create_rectangle(0, 0, fill_width, 12, fill=color, outline='')
    
    def _update_details(self, result):
        """Detaylar sekmesini güncelle."""
        self.details_text.config(state='normal')
        self.details_text.delete('1.0', tk.END)
        
        check = "✅"
        cross = "❌"
        
        text = f"""📏 UZUNLUK: {result.length} karakter

📝 KARAKTER ANALİZİ:
   {check if result.has_lowercase else cross} Küçük harf (a-z)
   {check if result.has_uppercase else cross} Büyük harf (A-Z)
   {check if result.has_digits else cross} Rakam (0-9)
   {check if result.has_special else cross} Özel karakter (!@#$...)

🎯 KARAKTER ÇEŞİTLİLİĞİ: {result.character_diversity}/4
🔤 BENZERSİZ KARAKTER: {result.unique_chars}

⚠️ GÜVENLİK KONTROLLERI:
   {"❌ Yaygın şifre tespit edildi!" if result.is_common else "✅ Yaygın şifre listesinde yok"}
   {"❌ Ardışık karakterler var" if result.has_sequential else "✅ Ardışık karakter yok"}
   {"❌ Tekrarlayan karakterler var" if result.has_repeated else "✅ Tekrar eden karakter yok"}

📊 TEKNİK BİLGİLER:
   Entropi: {result.entropy:.2f} bit
   Güçlülük Skoru: {result.score}/100
"""
        self.details_text.insert('1.0', text)
        self.details_text.config(state='disabled')
    
    def _update_crack_times(self, result):
        """Kırılma süresi sekmesini güncelle."""
        self.crack_text.config(state='normal')
        self.crack_text.delete('1.0', tk.END)
        
        text = f"""⚡ ZAFİYET SEVİYESİ: {result.vulnerability_level}

⏱️ TAHMİNİ KIRILMA SÜRELERİ:

"""
        for attack, time in result.times.items():
            text += f"   🔹 {attack}:\n      {time}\n\n"
        
        text += f"""
📈 TEKNİK DETAYLAR:
   Toplam Kombinasyon: {result.total_combinations:,}
   Entropi: {result.entropy_bits:.2f} bit

💡 NOT: Bu süreler ortalama değerlerdir.
   Gerçek saldırılarda %50 oranla daha kısa sürede
   kırılabilir.
"""
        self.crack_text.insert('1.0', text)
        self.crack_text.config(state='disabled')
    
    def _update_suggestions(self, result):
        """Öneriler sekmesini güncelle."""
        self.suggestions_text.config(state='normal')
        self.suggestions_text.delete('1.0', tk.END)
        
        text = "⚠️ UYARILAR:\n\n"
        if result.warnings:
            for w in result.warnings:
                text += f"   {w}\n"
        else:
            text += "   ✅ Kritik uyarı yok!\n"
        
        text += "\n\n💡 ÖNERİLER:\n\n"
        if result.suggestions:
            for s in result.suggestions:
                text += f"   {s}\n"
        
        text += """\n
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🛡️ GÜÇLÜ ŞİFRE İPUÇLARI:

• En az 12 karakter kullanın
• Büyük/küçük harf, rakam ve sembol karıştırın
• Kişisel bilgilerden kaçının (doğum tarihi, isim)
• Her hesap için farklı şifre kullanın
• Şifre yöneticisi kullanmayı düşünün
• İki faktörlü doğrulamayı aktifleştirin
"""
        self.suggestions_text.insert('1.0', text)
        self.suggestions_text.config(state='disabled')
    
    def _reset_display(self):
        """Ekranı sıfırla."""
        self.strength_canvas.delete('all')
        self.strength_label.config(text="Şifre girin...", fg=self.COLORS['text_secondary'])
        self.score_label.config(text="Skor: -")
        self.entropy_label.config(text="Entropi: - bit")
        
        for text_widget in [self.details_text, self.crack_text, self.suggestions_text]:
            text_widget.config(state='normal')
            text_widget.delete('1.0', tk.END)
            text_widget.insert('1.0', "Şifre girin...")
            text_widget.config(state='disabled')
    
    def run(self):
        """Uygulamayı başlat."""
        self.root.mainloop()


def main():
    app = ModernPasswordAnalyzerGUI()
    app.run()


if __name__ == "__main__":
    main()
