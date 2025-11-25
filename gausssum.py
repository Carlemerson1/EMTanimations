from manim import *
import numpy as np

class GaussSummation(Scene):
    def construct(self):
        # Set background
        self.camera.background_color = BLACK
        
        # ========== Title with gradient ==========
        title = Text("Gauss Summation", font="Charter", font_size=64, weight=BOLD)
        title.set_color_by_gradient("#d04fdb", "#8839c4")
        
        self.play(
            Write(title),
            run_time=1.5
        )
        self.wait(0.5)
        
        # Shift title upward
        self.play(
            title.animate.shift(UP * 2.5),
            run_time=0.8
        )
        
        # ========== Summation notation appears in center ==========
        summation = MathTex(
            r"\sum_{i=1}^{n} i",
            font_size=60,
            color="#cf67d6"
        )
        
        self.play(
            Write(summation),
            run_time=1.0
        )
        self.wait(0.3)
        
        # ========== Incremental expansion ==========
        # Each new term causes everything to shift left
        
        # Term 1: = 1
        equals_one = MathTex("= 1", font_size=60, color="#cf67d6")
        equals_one.next_to(summation, RIGHT, buff=0.2)
        
        self.play(
            summation.animate.shift(LEFT * 0.5),
            run_time=0.3
        )
        self.play(
            FadeIn(equals_one, shift=LEFT*0.2),
            run_time=0.3
        )
        
        # Term 2: + 2
        plus_two = MathTex("+ 2", font_size=60, color="#cf67d6")
        plus_two.next_to(equals_one, RIGHT, buff=0.03)
        
        self.play(
            VGroup(summation, equals_one).animate.shift(LEFT * 0.6),
            run_time=0.3
        )
        self.play(
            FadeIn(plus_two, shift=LEFT*0.2),
            run_time=0.3
        )
        
        # Term 3: + 3
        plus_three = MathTex("+ 3", font_size=60, color="#cf67d6")
        plus_three.next_to(plus_two, RIGHT, buff=0.03)
        
        self.play(
            VGroup(summation, equals_one, plus_two).animate.shift(LEFT * 0.6),
            run_time=0.3
        )
        self.play(
            FadeIn(plus_three, shift=LEFT*0.2),
            run_time=0.3
        )
        
        # Term 4: + ...
        plus_dots = MathTex(r"+ \cdots", font_size=60, color="#cf67d6")
        plus_dots.next_to(plus_three, RIGHT, buff=0.03)
        
        self.play(
            VGroup(summation, equals_one, plus_two, plus_three).animate.shift(LEFT * 0.8),
            run_time=0.3
        )
        self.play(
            FadeIn(plus_dots, shift=LEFT*0.2),
            run_time=0.3
        )
        
        # Term 5: + n
        plus_n = MathTex("+ n", font_size=60, color="#cf67d6")
        plus_n.next_to(plus_dots, RIGHT, buff=0.03)
        
        self.play(
            VGroup(summation, equals_one, plus_two, plus_three, plus_dots).animate.shift(LEFT * 0.7),
            run_time=0.3
        )
        self.play(
            FadeIn(plus_n, shift=LEFT*0.2),
            run_time=0.3
        )
        
        self.wait(0.4)
        
        # ========== Shift entire equation upward ==========
        full_equation = VGroup(summation, equals_one, plus_two, plus_three, plus_dots, plus_n)
        
        self.play(
            full_equation.animate.next_to(title, DOWN, buff=0.03).shift(RIGHT * 0.5),
            run_time=0.8
        )
        
        # ========== Add bracket and description ==========
        # Bracket underneath the equation
        bracket = Brace(full_equation, DOWN, buff=0.3, color=WHITE)
        
        self.play(
            Create(bracket),
            run_time=0.6
        )
        
        # Description appears word by word from center
        words = ["Sum", "of", "the", "first", "n", "natural", "numbers"]
        description_group = VGroup()
        
        # Create all words positioned
        for i, word in enumerate(words):
            word_text = Text(word, font_size=36, color=WHITE)
            if i == 0:
                word_text.next_to(bracket, DOWN, buff=0.3)
            else:
                word_text.next_to(description_group[-1], RIGHT, buff=0.15)
            description_group.add(word_text)
        
        # Center the entire description
        description_group.move_to(bracket.get_bottom() + DOWN * 0.6)
        
        # Animate each word appearing from center
        for word in description_group:
            # Start each word at center, small and transparent
            word.save_state()
            word.move_to(bracket.get_bottom() + DOWN * 0.6)
            word.scale(0.5)
            word.set_opacity(0)
            
            self.play(
                Restore(word),
                run_time=0.25
            )
        
        self.wait(2.0)


class GSdemo(GaussSummation):
    def construct(self):
        super().construct()
