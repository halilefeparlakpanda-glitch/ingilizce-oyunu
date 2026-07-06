import random
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.core.window import Window

# Mobil ekran uyumluluğu için arka plan rengini ayarlayalım
Window.clearcolor = (0.12, 0.16, 0.23, 1) # Lacivert/Koyu gri tonu

class İngilizceKartlariApp(App):
    def build(self):
        # Kelime veri tabanımız (Kelime: [Anlamı, Okunuşu])
        self.database = {
            "i can't go": ["gidemem", "ay kent go"], "i can't come": ["gelemem", "ay kent kam"],
            "i can't eat": ["yemek yiyemem", "ay kent it"], "i can't drink": ["içemem", "ay kent drink"],
            "i can't sleep": ["uyuyamıyorum", "ay kent slip"], "i can't talk": ["konuşamam", "ay kent tok"],
            "i can't hear": ["duyamıyorum", "ay kent hir"], "i can't see": ["göremiyorum", "ay kent si"],
            "i can't help": ["yardım edemem", "ay kent help"], "i can't wait": ["bekleyemem", "ay kent veyt"],
            "i can't find": ["bulamıyorum", "ay kent faynd"], "i can't open": ["açamıyorum", "ay kent open"],
            "i can't close": ["kapatamıyorum", "ay kent kloz"], "i can't fix": ["onaramıyorum", "ay kent fiks"],
            "i can't drive": ["süremem", "ay kent drayv"], "i can't swim": ["yüzemem", "ay kent swim"],
            "i can't work": ["çalışamıyorum", "ay kent vork"], "i can't play": ["oynayamıyorum", "ay kent pley"],
            "i can't stop": ["duramıyorum", "ay kent stap"], "i can't move": ["hareket edemem", "ay kent muv"],
            "i can't decide": ["karar veremem", "ay kent disayd"], "i can't remember": ["hatırlayamıyorum", "ay kent rimembır"],
            "i can't believe": ["inanamıyorum", "ay kent biliiv"], "i can't answer": ["cevap veremem", "ay kent ansır"],
            "i can't finish": ["bitiremem", "ay kent finish"]
        }
        
        self.keys = list(self.database.keys())
        self.correct_count = 0
        self.wrong_count = 0
        self.current_key = ""

        # Ana dikey düzen
        main_layout = BoxLayout(orientation='vertical', padding=20, spacing=15)

        # Skor Tablosu
        self.score_label = Label(
            text="Doğru: 0  |  Yanlış: 0", 
            font_size='16sp', 
            size_hint_y=0.1,
            color=(0.58, 0.64, 0.72, 1)
        )
        main_layout.add_widget(self.score_label)

        # Soru Kartı Alti (Koyu kutu efekti)
        self.question_label = Label(
            text="YÜKLENİYOR...", 
            font_size='24sp', 
            bold=True,
            size_hint_y=0.3,
            color=(1, 1, 1, 1)
        )
        main_layout.add_widget(self.question_label)

        # Cevap Giriş Kutusu
        self.answer_input = TextInput(
            hint_text="İngilizcesini yazın...", 
            multiline=False, 
            font_size='18sp',
            size_hint_y=0.15,
            padding=[10, 10, 10, 10],
            background_color=(0.12, 0.16, 0.23, 1),
            foreground_color=(1, 1, 1, 1)
        )
        # Klavyeden Enter'a basınca da cevaplasın
        self.answer_input.bind(on_text_validate=self.check_answer)
        main_layout.add_widget(self.answer_input)

        # Cevapla Butonu
        btn = Button(
            text="CEVAPLA", 
            font_size='18sp', 
            bold=True,
            size_hint_y=0.15,
            background_color=(0.06, 0.73, 0.51, 1) # Yeşil renk
        )
        btn.bind(on_press=self.check_answer)
        main_layout.add_widget(btn)

        # Geri Bildirim Alanı (Doğru/Yanlış mesajı için)
        self.feedback_label = Label(
            text="", 
            font_size='14sp', 
            size_hint_y=0.2,
            halign='center',
            valign='middle'
        )
        self.feedback_label.bind(size=self.feedback_label.setter('text_size'))
        main_layout.add_widget(self.feedback_label)

        # İlk soruyu getir
        self.next_question()

        return main_layout

    def next_question(self):
        self.answer_input.text = ""
        self.current_key = random.choice(self.keys)
        # Türkçe anlamını büyük harfle ekrana yazdırıyoruz
        self.question_label.text = f'"{self.database[self.current_key][0].upper()}"'

    def check_answer(self, instance):
        user_answer = self.answer_input.text.strip().lower()
        
        if not user_answer:
            return

        if user_answer == self.current_key.lower():
            self.correct_count += 1
            self.feedback_label.text = "✅ Harika! Doğru cevap."
            self.feedback_label.color = (0.06, 0.73, 0.51, 1)
        else:
            self.wrong_count += 1
            dogru = self.current_key
            okunus = self.database[self.current_key][1]
            self.feedback_label.text = f"❌ Yanlış!\nDoğrusu: {dogru}\nOkunuşu: [{okunus}]"
            self.feedback_label.color = (0.94, 0.27, 0.27, 1)

        self.score_label.text = f"Doğru: {self.correct_count}  |  Yanlış: {self.wrong_count}"
        self.next_question()

if __name__ == '__main__':
    İngilizceKartlariApp().run()
