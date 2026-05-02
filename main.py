from math import floor, exp
from typing import Callable

from manim import * # pyright: ignore[reportWildcardImportFromLibrary]

BPM = 132
BPS = BPM / 60
BEATS = 1 / BPS
MEASURES = 4 * BEATS

height = 4.0 * 2
width = height * (16/9)

class Text4Directions(Animation):
    def __init__(self, texts: VGroup, **kwargs):
        super().__init__(texts, **kwargs)
        self.texts = texts
    
    def interpolate_mobject(self, alpha: float) -> None:
        self.texts[0].set_opacity(alpha > 0/4)
        self.texts[1].set_opacity(alpha > 1/4)
        self.texts[2].set_opacity(alpha > 2/4)
        self.texts[3].set_opacity(alpha > 3/4)

class Text4Middle(Animation):
    def __init__(self, texts: VGroup, **kwargs):
        super().__init__(texts, **kwargs)
        self.texts = texts
    
    def interpolate_mobject(self, alpha: float) -> None:
        a = floor(alpha * 4)
        if a > 3:
            return
        delay = 2 / 32
        show = (alpha) % 0.25 > delay  
        self.texts[0].set_opacity((a == 0) and show)
        self.texts[1].set_opacity((a == 1) and show)
        self.texts[2].set_opacity((a == 2) and show)
        self.texts[3].set_opacity((a == 3) and show)

def JText(s: str, font_size=27.0, stroke_width=2.0) -> Text:
    return Text(s, font_size=font_size, font="Ebrima", stroke_width=stroke_width)

def expdecay(k: float) -> Callable[[float], float]:
    def inner(alpha: float):
        return (1 - exp(-k*alpha))/(1 - exp(-k))
    return inner

class IntroScene(ThreeDScene):
    def create_text4directions(self, s1: str, s2: str, s3: str, s4: str) -> Text4Directions:
        北 = JText(s1)
        西 = JText(s2)
        南 = JText(s3)
        東 = JText(s4)

        北.move_to(UP*(height/2 - 0.5))
        西.rotate(90*DEGREES).move_to(LEFT*(width/2 - 0.5))
        南.rotate(180*DEGREES).move_to(DOWN*(height/2 - 0.5))
        東.rotate(270*DEGREES).move_to(RIGHT*(width/2 - 0.5))

        北.set_opacity(0)
        西.set_opacity(0)
        南.set_opacity(0)
        東.set_opacity(0)

        vgroup = VGroup(北, 西, 南, 東)
        return Text4Directions(vgroup)
    
    def create_text4middle(self, s1: str, s2: str, s3: str, s4: str) -> Text4Middle:
        return Text4Middle(VGroup(JText(s1), JText(s2), JText(s3), JText(s4)))

    def construct(self):
        # Trivial parts
        ta1 = self.create_text4directions(
            "Paper scraps scattered all over the place,",
            "Written are my delusions tangled,",
            "On the stone bridge I wrote something strange,",
            "I became addicted to the mystery."
        )
        ta2 = self.create_text4directions(
            "In the direction the Earth rotates,",
            "Seeing the water glide so smoothly,",
            "Passion set ablaze by some mystery,",
            "Left the island carried by the breeze."
        )

        ta3 = self.create_text4directions(
            "Through an unknown matrix written,",
            "The philosophy revealed itself,",
            "Chanting of the stars high up in the sky,",
            "That’s when I finally began to believe."
        )

        negative_one = JText("-1", 81, 2)

        self.wait(1*MEASURES)
        self.add_mobjects_from_animations([ta1])
        self.play(ta1, run_time=8*MEASURES, rate_func=linear)
        self.clear()
        self.add_mobjects_from_animations([ta2])
        self.play(ta2, run_time=8*MEASURES, rate_func=linear)
        self.add(negative_one)
        self.play(ta2.texts.animate.set_opacity(0), run_time=2*MEASURES, rate_func=linear)
        self.wait(6*MEASURES)
        self.remove(negative_one)
        self.add_mobjects_from_animations([ta3])
        self.play(ta3, run_time=8*MEASURES, rate_func=linear)
        self.clear()

        # ethanol section
        tfilthy_room = JText("The smell overwhelmed the filthy room, the smell might have just been,")
        self.add(tfilthy_room)
        self.wait(2*MEASURES)
        self.add(JText("The odor of ethanol,").next_to(tfilthy_room, DOWN))
        self.wait(2*MEASURES)
        self.clear()
        self.camera.set_focal_distance(5)
        ttapestry_of = JText("That was just the tapestry of decaying flesh, it seems.")
        ttapestry_of.move_to(IN * -0.2)
        self.add(ttapestry_of)
        self.wait(3*MEASURES)

        self.play(
            ttapestry_of.animate.rotate(-90 * DEGREES, axis=UP),
            run_time=3/4 * MEASURES,
            rate_func=linear
        )
        self.wait(1/4 * MEASURES)
        self.clear()

        ta4 = self.create_text4directions("Northward", "Westward", "Southward", "Eastward")
        ta5 = self.create_text4middle(
            "suspended constellations,", 
            "guided by the moonlight,", 
            "receiving the sun, oh so bright,", 
            "facing Earth, heading towards the land,"
        )

        self.play(ta4, ta5, run_time=8*MEASURES, rate_func=linear)
        ta6 = JText("And so I continued on.")
        self.clear()
        self.add(ta6)
        self.play(ta6.animate.set_opacity(0).scale(0.9), run_time=1.5*MEASURES, rate_func=linear)
        self.clear()
        self.wait(0.5*MEASURES - 0.5*BEATS)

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

class ChorusScene(ThreeDScene):
    def construct(self):
        self.camera.set_focal_distance(5)

        ta1 = ThreeSlidyWords("And I spin, ", "I’m rolling, ", "and whirling around,", "And my right fist, I raise it over my head,")
        self.play(ta1)
        self.clear()

        t2, t3 = JText("The place, where the pincer struck, should I,"), JText("Should I intervene over there?")
        t2.move_to(IN * -0.2)
        t3.move_to(IN * -0.2)
        self.play(t2.animate.move_to(UP*(height/2 - 1) + IN * -0.2), run_time=2*MEASURES, rate_func=expdecay(5.0))
        self.play(t3.animate.move_to(DOWN*(height/2 - 1) + IN * -0.2), run_time=1.25*MEASURES, rate_func=expdecay(5.0))
        self.play(t2.animate.rotate(90*DEGREES, UP), t3.animate.rotate(-90*DEGREES, UP), run_time=0.50*MEASURES, rate_func=expdecay(-1.1))
        self.clear()
        self.wait(0.25*MEASURES)

        t4, t5 = JText("The cheaply made pedestal will askew,"), JText("It’ll lose its place, don’t you agree?")
        self.play(t4.animate.move_to(UP*(height/2 - 1) + IN * -0.2), run_time=2*MEASURES, rate_func=expdecay(5.0))
        self.play(t5.animate.move_to(DOWN*(height/2 - 1) + IN * -0.2), run_time=2*MEASURES, rate_func=expdecay(5.0))
        self.clear()

        t6 = JText("And above the canal there was something new,").scale(1/1.1)
        self.play(t6.animate.scale(1.1), run_time=2*MEASURES, rate_func=linear)
        self.clear()

        t7 = JText("It turned out to be decadentism.")
        self.add(t7)
        self.wait(1*MEASURES)
        self.clear()

# 9 MEASURES total
class QuaternionsScene(ThreeDScene):
    def construct(self):
        self.wait(9*MEASURES)

class AvantGarde(Animation):
    def __init__(self, s1: str, s2: str, scale: bool):
        self.scale = scale
        t1 = JText(s1)
        t2 = JText(s2).next_to(t1, RIGHT)
        self.texts = VGroup(t1, t2).move_to(ORIGIN)
        if self.scale:
            self.texts.scale(0.75)
        self.iwidth = self.texts.width
        self.iheight = self.texts.height
        
        super().__init__(self.texts)
        self.set_run_time(4*MEASURES)
        self.set_rate_func(linear)
    
    def interpolate_mobject(self, alpha: float) -> None:
        alpha *= 4*MEASURES / self.run_time
        self.texts[1].set_opacity(alpha > 0.5)
        if self.scale:
            self.texts.width = self.iwidth*(1 + alpha/4)
            self.texts.height = self.iheight*(1 + alpha/4)

class AvantGardeScene(Scene):
    def construct(self):
        ag1 = AvantGarde("The political effect of new artistry,", "the forward and avant-garde,", True)
        ag2 = AvantGarde("Paved the way for innovation and reform,", "elevating us,", True)
        ag3 = AvantGarde("As expression, and research, and production,", "became a trinity, society moved forth", False)
        self.play(ag1)
        self.clear()
        self.play(ag2, run_time=3.75*MEASURES)
        self.clear()
        self.play(ag3)
        self.clear()
        t4 = JText("Everything moved towards the left hand side.")
        self.play(t4.animate.move_to(LEFT * (width/2)), run_time=3*MEASURES, rate_func=linear)
        self.clear()
        self.wait(1*MEASURES)

class ChorusScene2(ThreeDScene):
    def construct(self):
        self.camera.set_focal_distance(5)

        ta1 = ThreeSlidyWords("And I spin, ", "I’m rolling, ", "and whirling around,", "And I’m twisting the fist of my right hand,")
        self.play(ta1)
        self.clear()

        t2, t3 = JText("Are the points, when you compare them,"), JText("Actually something novel?")
        t2.move_to(IN * -0.2)
        t3.move_to(IN * -0.2)
        self.play(t2.animate.move_to(UP*(height/2 - 1) + IN * -0.2), run_time=2*MEASURES, rate_func=expdecay(5.0))
        self.play(t3.animate.move_to(DOWN*(height/2 - 1) + IN * -0.2), run_time=1.25*MEASURES, rate_func=expdecay(5.0))
        self.play(t2.animate.rotate(90*DEGREES, UP), t3.animate.rotate(-90*DEGREES, UP), run_time=0.50*MEASURES, rate_func=expdecay(-1.1))
        self.clear()

        t4, t5 = JText("The way of the old customs, it surely,"), JText("It will surely fall over and dissolve.")
        self.play(t4.animate.move_to(UP*(height/2 - 1) + IN * -0.2), run_time=2*MEASURES, rate_func=expdecay(5.0))
        self.play(t5.animate.move_to(DOWN*(height/2 - 1) + IN * -0.2), run_time=2*MEASURES, rate_func=expdecay(5.0))
        self.clear()

        t6 = JText("And above the canal was something inscribed,").scale(1/1.1)
        self.play(t6.animate.scale(1.1), run_time=2*MEASURES, rate_func=linear)
        self.clear()

        t7 = JText("It turned out to be the avant-garde.")
        self.add(t7)
        self.wait(1.75*MEASURES)
        self.clear()

class QuaternionsScene2(ThreeDScene):
    def construct(self):
        self.wait(7.5*MEASURES)

class RadicalsScene(Scene):
    def construct(self):
        t1 = JText("The fate as it relates to motion, controlled by them,")
        self.play(t1.animate.scale(0.8), run_time=4*MEASURES, rate_func=linear)
        self.clear()
        t2 = JText("Controlled by the generators of the four directions.")
        self.play(t2.animate.scale(0.8), run_time=4*MEASURES, rate_func=linear)
        self.clear()
        t3 = JText("By those mappings, of directions,")
        t4 = JText("Those mappings that are radicals.")
        t4.next_to(t3, DOWN)
        self.add(t3)
        self.wait(1.75*MEASURES)
        self.add(t4)
        self.wait(2.25*MEASURES)
        self.clear()
        self.wait(1*MEASURES)

class ChorusScene3(ThreeDScene):
    def construct(self):
        self.camera.set_focal_distance(5)

        ta1 = ThreeSlidyWords("So just spin!", " And roll!", "And whirl around!", "And then smash the clock, break the hands into halves!")
        self.play(ta1)
        self.clear()

        t2, t3 = JText("This dead, utterly lethargic stance,"), JText("Can it be controlled at all?")
        t2.move_to(IN * -0.2)
        t3.move_to(IN * -0.2)
        self.play(t2.animate.move_to(UP*(height/2 - 1) + IN * -0.2), run_time=2*MEASURES, rate_func=expdecay(5.0))
        self.play(t3.animate.move_to(DOWN*(height/2 - 1) + IN * -0.2), run_time=1.25*MEASURES, rate_func=expdecay(5.0))
        self.play(t2.animate.rotate(90*DEGREES, UP), t3.animate.rotate(-90*DEGREES, UP), run_time=0.50*MEASURES, rate_func=expdecay(-1.1))
        self.clear()
        self.wait(0.25*MEASURES)

        t4, t5 = JText("Anyway, I abandoned the pedestal,"), JText("And I left the Earth behind, abandoned too.")
        self.play(t4.animate.move_to(UP*(height/2 - 1) + IN * -0.2), run_time=2*MEASURES, rate_func=expdecay(5.0))
        self.play(t5.animate.move_to(DOWN*(height/2 - 1) + IN * -0.2), run_time=2*MEASURES, rate_func=expdecay(5.0))
        self.clear()

        t6 = JText("And above the canal something had sprouted,").scale(1/1.1)
        self.play(t6.animate.scale(1.1), run_time=2*MEASURES, rate_func=linear)
        self.clear()

        t7 = JText("It turned out to be decadentism.")
        self.add(t7)
        self.wait(1*MEASURES)
        self.clear()

class EndingScene(Scene):
    def construct(self):
        self.wait(9*MEASURES)