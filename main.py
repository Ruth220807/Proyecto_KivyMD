from kivy.app import App
from kivy.uix.label import Label

class MainApp(App):
    def build(self):
        return Label(text="¡Hola Mundo desde Kivy (Entorno Listo)!", font_size='24sp')

if __name__ == "__main__":
    MainApp().run()