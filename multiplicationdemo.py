from manim import *
import numpy as np

# Defining classes for various mathematical visualizations
class MultiplicationAsArea(Scene):
    def __init__(self, rows=3, cols=5, **kwargs):
        """
        Create a multiplication as area animation.
        
        Args:
            rows: Number of rows in the grid
            cols: Number of columns in the grid
        """
        self.rows = rows
        self.cols = cols
        super().__init__(**kwargs)

    def construct(self):
        # Define grid dimensions
        rows = self.rows
        cols = self.cols

        # Adjust spacing based on grid size
        max_dim = max(rows, cols)
        if max_dim <= 5:
            dot_spacing = 0.7
        elif max_dim <= 10:
            dot_spacing = 0.5
        else:
            dot_spacing = 0.3

        # Create a grid of dots (cool blue circles)
        dots = VGroup()
        for i in range(rows):
            for j in range(cols):
                dot = Dot(
                    point = [j * dot_spacing - (cols - 1) * dot_spacing / 2,
                          i * dot_spacing - (rows - 1) * dot_spacing / 2, 
                          0],
                    color = BLUE,
                    radius = 0.08
                )
                dots.add(dot)

        # Create labels for rows and columns
        row_label = Text(str(rows), color=WHITE, font_size=36)
        row_label.next_to(dots, LEFT, buff=0.5)

        col_label = Text(str(cols), color=WHITE, font_size=36)
        col_label.next_to(dots, UP, buff=0.5)

        
        # Show the dots
        self.play(FadeIn(dots),
                  FadeIn(row_label),
                  FadeIn(col_label),
                  run_time=0.5
        )
        self.wait(0.3)

        # Create unit squares from dots
        squares = VGroup()
        for i in range(rows):
            for j in range(cols):
                square = Square(
                    side_length=dot_spacing * 0.85,
                    stroke_color=TEAL,
                    stroke_width=2,
                    fill_color=BLUE,
                    fill_opacity=0.5
                )
                square.move_to(
                    [j * dot_spacing - (cols - 1) * dot_spacing / 2,
                     i * dot_spacing - (rows - 1) * dot_spacing / 2, 
                     0]
                )
                squares.add(square)

        # Animate the transformation from dots to squares
        self.play(
            ReplacementTransform(dots, squares),
            run_time=0.5
        )
        self.wait(0.2)

        # Create the final rectamgle representing the area
        rect_width = cols * dot_spacing * 0.85
        rect_height = rows * dot_spacing * 0.85
        final_rectangle = Rectangle(
            width=rect_width,
            height=rect_height,
            stroke_color=TEAL,
            stroke_width=3,
            fill_color=TEAL,
            fill_opacity=0.6
        )

        # Create the area label (product) in white
        area = rows * cols
        area_label = Text(str(area), color=WHITE, font_size=48)
        area_label.move_to(final_rectangle.get_center())

        #Merge squares into final rectangle with label
        self.play(
            ReplacementTransform(squares, final_rectangle),
            FadeOut(row_label),
            FadeOut(col_label),
            run_time=0.5
        )
        self.wait(0.2)
        self.play(
            FadeIn(area_label),
            run_time=0.3
        )
        self.wait(0.3)

        # Fade all
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time = 0.5
        )

# Example subclass for 3x5 multiplication
class Multiplication3x5(MultiplicationAsArea):
    def __init__(self, **kwargs):
        super().__init__(rows=3, cols=5, **kwargs)
        
