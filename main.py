from kivy.app import App
from kivy.uix.widget import Widget
from kivy.graphics import Color, Rectangle
from kivy.uix.label import Label

class SpaceBlaster(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        with self.canvas:
            Color(0.05, 0.08, 0.18)
            self.bg = Rectangle(pos=self.pos, size=self.size)
        self.bind(pos=self.update_bg, size=self.update_bg)
        self.add_widget(Label(
            text="SPACE BLASTER",
            font_size=30,
            pos_hint={"center_x": 0.5, "center_y": 0.7}
        ))

    def update_bg(self, *args):
        self.bg.pos = self.pos
        self.bg.size = self.size

class GameApp(App):
    def build(self):
        return SpaceBlaster()

GameApp().run()
