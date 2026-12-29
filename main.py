from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.graphics import Color, Rectangle, Ellipse
from kivy.utils import get_color_from_hex
from random import randint

class Game(App):
    def build(self):
        self.score=0
        self.rootbox=BoxLayout(orientation="vertical",padding=25,spacing=14)
        with self.rootbox.canvas.before:
            Color(*get_color_from_hex("#101936"))
            self.bg=Rectangle(pos=self.rootbox.pos,size=self.rootbox.size)
            Color(.25,.35,.8,.22)
            self.bubbles=[Ellipse(pos=(x,y),size=(s,s)) for x,y,s in [(20,80,130),(220,400,170),(50,650,90)]]
        self.rootbox.bind(pos=self.resize,size=self.resize)
        self.start()
        return self.rootbox
    def resize(self,*a):
        self.bg.pos=self.rootbox.pos; self.bg.size=self.rootbox.size
    def label(self,text,size=24):
        w=Label(text=text,font_size=size); self.rootbox.add_widget(w); return w
    def button(self,text,fn):
        b=Button(text=text,size_hint_y=None,height=55,background_normal="",background_color=(.25,.4,.8,1)); b.bind(on_release=fn); self.rootbox.add_widget(b)
    def field(self,hint):
        w=TextInput(hint_text=hint,multiline=False,size_hint_y=None,height=55); self.rootbox.add_widget(w); return w
    def start(self):
        self.rootbox.clear_widgets()
        self.label("Guess It Game",38)
        self.label("Created by Asad Nihal",18)
        self.button("Sign in (local demo)",self.login)
        self.button("Play as Guest",lambda *_:self.play())
    def login(self,*a):
        self.rootbox.clear_widgets(); self.label("Enter your player name")
        self.name=self.field("Player name")
        self.button("Start game",lambda *_:self.play() if self.name.text.strip() else None)
        self.button("Back",lambda *_:self.start())
    def play(self):
        self.rootbox.clear_widgets()
        self.status=self.label("",22)
        self.number=self.label("",38)
        self.guess=self.field("Enter a number from 1 to 10")
        self.button("Guess",self.check)
        self.feedback=self.label("",20)
        self.next()
    def next(self):
        self.target=randint(1,10); self.number.text="Guess the number"
        self.status.text=f"Score: {self.score} | Medal: {self.medal()}"
        self.guess.text=""
    def medal(self):
        if self.score>=100: return "Ruby"
        if self.score>=75: return "Platinum"
        if self.score>=50: return "Gold"
        if self.score>=25: return "Silver"
        return "Bronze"
    def check(self,*a):
        try: n=int(self.guess.text)
        except ValueError:
            self.feedback.text="Enter a whole number!"; return
        if not 1<=n<=10:
            self.feedback.text="Choose from 1 to 10!"; return
        if n==self.target:
            self.score+=10; self.feedback.text="Correct! +10"
        else:
            self.score-=1; self.feedback.text=f"Wrong! -1. It was {self.target}"
        self.next()

if __name__=="__main__":
    Game().run()
