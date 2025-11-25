from manim import *
import numpy as np

class PythagoreanTheorem(Scene):
    def __init__(self, a=3, b=4, **kwargs):
        """
        Create a Pythagorean theorem animation.
        
        Args:
            a: Length of side a
            b: Length of side b
        """
        self.a = a
        self.b = b
        self.c = (a**2 + b**2)**0.5
        super().__init__(**kwargs)

    def construct(self):
        a = self.a
        b = self.b
        c = self.c

        # Adjust scale based on triangle size
        scale = 0.6
        # max_side = max(a, b)
        # if max_side <= 4:
        #     scale = 1.2
        # elif max_side <= 10:
        #     scale = 0.8
        # else:
        #     scale = 0.5

        # Create right triangle
        triangle = Polygon(
            ORIGIN,
            [b * scale, 0, 0],
            [0, a * scale, 0],
            stroke_color = TEAL,
            stroke_width = 3,
            fill_color = BLUE,
            fill_opacity = 0.3
        )
        triangle.move_to(ORIGIN)

        # Create squares on each side
        # Square on side a (vertical)
        square_a = Square(
            side_length = a * scale,
            stroke_color = BLUE,
            stroke_width = 2,
            fill_color = BLUE,
            fill_opacity = 0.5
        )
        square_a.next_to(triangle, LEFT, buff=0)
        square_a.align_to(triangle, DOWN)

        # Square on side b (horizontal)
        square_b = Square(
            side_length = b * scale,
            stroke_color = BLUE,
            stroke_width = 2,
            fill_color = BLUE,
            fill_opacity = 0.5
        )
        square_b.next_to(triangle, DOWN, buff=0)
        square_b.align_to(triangle, LEFT)

        # Square on side c (hypotenuse)
        square_c = Square(
            side_length = c * scale,
            stroke_color = PURPLE,
            stroke_width = 2,
            fill_color = PURPLE,
            fill_opacity = 0.5
        )

        # Position the hypotenuse square
        hyp_start = triangle.get_vertices()[0]
        hyp_end = triangle.get_vertices()[2]
        angle = np.arctan2(b, a)
        square_c.rotate(angle, about_point = ORIGIN)
        square_c.move_to(hyp_start, aligned_edge=DL)

        # Create labels for the sides
        label_a = MathTex(f"a={a}", color = WHITE, font_size=36)
        label_a.next_to(square_a, LEFT, buff=0.2)

        label_b = MathTex(f"b={b}", color = WHITE, font_size=36)
        label_b.next_to(square_b, DOWN, buff=0.2)

        label_c = MathTex(f"c={c:.1f}", color = WHITE, font_size=36)
        label_c.next_to(square_c, UP, buff=0.2)
        label_c.shift(RIGHT * 1.5)
        label_c.shift(DOWN * 1.0)

        # Create area labels
        area_a = MathTex(f"a^2={a**2}", color = WHITE, font_size=30)
        area_a.move_to(square_a.get_center())
        area_b = MathTex(f"b^2={b**2}", color = WHITE, font_size=30)
        area_b.move_to(square_b.get_center())
        area_c = MathTex(f"c^2={c**2:.1f}", color = WHITE, font_size=30)
        area_c.move_to(square_c.get_center())

        # Animation sequence
        self.play(Create(triangle), run_time = 0.5)
        self.wait(0.2)

        self.play(
            Create(square_a),
            Create(square_b),
            FadeIn(label_a),
            FadeIn(label_b),
            run_time = 0.7
        )
        self.wait(0.3)

        # Show area labels for a and b
        self.play(
            FadeIn(area_a),
            FadeIn(area_b),
            run_time = 0.4
        )
        self.wait(0.3)

        # Show square on hypotenuse
        self.play(
            Create(square_c),
            run_time = 0.4
        )
        self.wait(0.3)

        # Show area label for c
        self.play(
            FadeIn(label_c),
            FadeIn(area_c),
            run_time = 0.4
        )
        self.wait(0.3)

        # Remove squares and area labels
        self.play(
            FadeOut(square_a),
            FadeOut(square_b),
            FadeOut(square_c),
            FadeOut(area_a),
            FadeOut(area_b),
            FadeOut(area_c),
            run_time = 0.4
        )
        self.wait(0.3)

        # Move side labels closer to triangle
        self.play(
            label_a.animate.next_to(triangle, LEFT, buff=0.2),
            label_b.animate.next_to(triangle, DOWN, buff=0.2),
            label_c.animate.next_to(triangle, UP, buff=0.2).shift(RIGHT * 1.0).shift(DOWN * 1.0),
            run_time = 0.4
        )
        self.wait(0.5)

        # Show the theorem
        theorem = MathTex(
            f"{a}^2 + {b}^2 = {c:.1f}^2",
            color = WHITE,
            font_size=48
        )
        theorem.to_edge(UP, buff=0.9)

        # Display the theorem
        self.play(
            Write(theorem),
            run_time = 0.5
        )
        self.wait(0.5)

        # Change the theorem to general form
        general_theorem = MathTex(
            "a^2 + b^2 = c^2",
            color = WHITE,
            font_size=48
        )
        general_theorem.to_edge(UP, buff=0.9)

        # Transform to general theorem
        self.play(
            Transform(theorem, general_theorem),
            run_time = 0.3
        )
        self.wait(1)

        # Fade out everything
        self.play(
            FadeOut(triangle),
            FadeOut(label_a),
            FadeOut(label_b),
            FadeOut(label_c),
            FadeOut(theorem),
            FadeOut(general_theorem),
            run_time = 0.5
        )

# Example subclass for 3-4-5 triangle
class Pythagorean345(PythagoreanTheorem):
    def __init__(self, **kwargs):
        super().__init__(a=3, b=4, **kwargs)