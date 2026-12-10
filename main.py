from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
import random

class MyApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=30, spacing=20)

        self.secret = random.randint(1, 10)
        
        self.label = Label(text="Я загадал число от 1 до 10.\nПопробуй угадать!", font_size=30)

        self.entry = TextInput(
            hint_text="Введи число тут", 
            font_size=40, 
            multiline=False,
            size_hint_y=None, 
            height=100
        )

        self.btn = Button(
            text="ПРОВЕРИТЬ", 
            font_size=40, 
            background_color=(0, 0.5, 1, 1),
            size_hint_y=None, 
            height=120
        )
        self.btn.bind(on_press=self.check_guess)

        layout.add_widget(self.label)
        layout.add_widget(self.entry)
        layout.add_widget(self.btn)

        return layout

    def check_guess(self, instance):
        if self.btn.text == "ИГРАТЬ ЗАНОВО":
            self.secret = random.randint(1, 10)
            self.label.text = "Я загадал число от 1 до 10.\nПопробуй угадать!"
            self.label.color = (1, 1, 1, 1)
            self.btn.text = "ПРОВЕРИТЬ"
            self.btn.background_color = (0, 0.5, 1, 1)
            self.entry.text = ""
            return

        try:
            guess = int(self.entry.text)
            
            if guess == self.secret:
                self.label.text = "ТЫ УГАДАЛ! 🎉"
                self.label.color = (0, 1, 0, 1)
                self.btn.text = "ИГРАТЬ ЗАНОВО"
                self.btn.background_color = (1, 0.5, 0, 1)
            elif guess < self.secret:
                self.label.text = "Моё число БОЛЬШЕ."
                self.label.color = (1, 0, 0, 1)
            else:
                self.label.text = "Моё число МЕНЬШЕ."
                self.label.color = (1, 0, 0, 1)
                
            self.entry.text = ""
            
        except ValueError:
            self.label.text = "Ошибка! Вводи только цифры."
            self.entry.text = ""

MyApp().run()
