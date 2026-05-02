from manim import *
from math import exp

BPM = 132
BPS = BPM / 60
BEATS = 1 / BPS
MEASURES = 4 * BEATS

height = 4.0 * 2
width = height * (16/9)

def JText(s: str, font_size=54.0, stroke_width=4.0):
    return Text(s, font_size=font_size, font="Noto Sans JP", stroke_width=stroke_width)

def expdecay(k: float):
    def inner(alpha: float):
        return (1 - exp(-k*alpha))/(1 - exp(-k))
    return inner

class ThreeSlidyWords(Animation):
    def __init__(self, s1: str, s2: str, s3: str, s4: str, **kwargs):
        self.words = VGroup(JText(s1), JText(s2), JText(s3))
        self.appear_text = JText(s4)
        super().__init__(VGroup(self.words, self.appear_text), **kwargs)
        self.words.set_opacity(0).arrange(RIGHT).move_to(ORIGIN)
        self.appear_text.move_to(ORIGIN)
        self.starts = [p.get_center() for p in self.words]
        self.length = 4*MEASURES
        self.set_run_time(self.length)
        self.set_rate_func(linear)
        self.e = expdecay(9.0)
    
    def interpolate_mobject(self, alpha: float) -> None:
        fin = UP * (height/2 - 1)
        a1 = self.e(alpha)
        a2 = self.e(alpha - (0.5*MEASURES)/self.length)
        a3 = self.e(alpha - (1*MEASURES)/self.length)
        self.words[0].move_to(self.starts[0] + fin*a1).set_opacity(a1 > 0)
        self.words[1].move_to(self.starts[1] + fin*a2).set_opacity(a2 > 0)
        self.words[2].move_to(self.starts[2] + fin*a3).set_opacity(a3 > 0)
        self.appear_text.set_opacity(alpha > (2*MEASURES)/self.length)

class MainScene(Scene):
    def construct(self):
        ta1 = ThreeSlidyWords("回れ！", "転がれ！", "渦巻け！", "時計の針を圧し折れ！")
        self.play(ta1)
        self.clear()