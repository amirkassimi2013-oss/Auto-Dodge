from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

class AutoDodgeApp(App):
    def build(self):
        layout = BoxLayout(orientation="vertical", padding=25, spacing=20)

        layout.add_widget(Label(
            text="AUTO DODGE",
            font_size=32
        ))

        self.status = Label(
            text="● EN ATTENTE",
            font_size=20
        )
        layout.add_widget(self.status)

        button = Button(
            text="LANCER L'ANALYSE",
            size_hint=(1, 0.3)
        )
        button.bind(on_press=self.analyser)
        layout.add_widget(button)

        return layout

    def analyser(self, instance):
        self.status.text = "ANALYSE PRÊTE"

AutoDodgeApp().run()