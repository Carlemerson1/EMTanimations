from manim import *
import numpy as np

class SineVProjIntegral(Scene):
    def construct(self):
        # Create axes for unit circle (on the left side)
        circle_axes = Axes(
            x_range=[-1.5, 1.5, 0.5],
            y_range=[-1.5, 1.5, 0.5],
            x_length=4,
            y_length=4,
            axis_config={"color": BLUE_D, "stroke_width": 2},
            tips=False,
        ).shift(LEFT * 3.5)


        # Create unit circle
        # Calculate the visual radius: distance from origin to (1,0) in screen coordinates
        visual_radius = np.linalg.norm(circle_axes.c2p(1, 0) - circle_axes.c2p(0, 0))

        unit_circle = Circle(
            radius = visual_radius,
            color = BLUE_D,
            stroke_width = 3
        ).move_to(circle_axes.c2p(0, 0))

        # Label for unit circle
        circle_label = MathTex("Unit\\ Circle").next_to(unit_circle, UP, buff=1)

        # Angle theta
        theta = ValueTracker(0)

        radius_line = always_redraw(
            lambda: Line(
                circle_axes.c2p(0, 0),
                circle_axes.c2p(np.cos(theta.get_value()), np.sin(theta.get_value())),
                color=WHITE,
                stroke_width=3
            )
        )

        # Point on the circle
        circle_point = always_redraw(
            lambda: Dot(
                circle_axes.c2p(np.cos(theta.get_value()), np.sin(theta.get_value())),
                color=PURE_RED,
                radius=0.08
            )
        )

        # Radius label
        radius_label = MathTex("1", color=WHITE, font_size=28)
        radius_label.next_to(radius_line, UR, buff=0.1)

        #Theta arc
        theta_arc = always_redraw(
            lambda: Arc(
                radius=0.4,
                start_angle=0,
                angle=theta.get_value(),
                color=WHITE,
                stroke_width=2,
                arc_center=ORIGIN
            ).shift(circle_axes.c2p(0, 0))
        )

        # Theta label
        theta_label = always_redraw(
            lambda: MathTex(r"\theta", color=WHITE, font_size=32).next_to(
                circle_axes.c2p(0.3 * np.cos(theta.get_value() / 2), 
                            0.3 * np.sin(theta.get_value() / 2)),
                    RIGHT if theta.get_value() < PI / 2 else UP,
                    buff=0.1
            )
        )

        #Vertical projection line
        projection_line = always_redraw(
            lambda: DashedLine(
                circle_axes.c2p(np.cos(theta.get_value()), np.sin(theta.get_value())),
                circle_axes.c2p(np.cos(theta.get_value()), 0),
                color=PURPLE,
                stroke_width=2,
                dash_length=0.1
            )
        )

        #Point on y-axis showing sin(theta)
        y_axis_point = always_redraw(
            lambda: Dot(
                circle_axes.c2p(0, np.sin(theta.get_value())),
                color = PURE_RED,
                radius=0.06
            )
        )

        # Sin(theta) label
        sin_label = always_redraw(
            lambda: MathTex(r"\sin(\theta)=", f"{np.sin(theta.get_value()):.2f}", color=WHITE, font_size=28).next_to(
                circle_axes.c2p(-0.5, np.sin(theta.get_value())),
                LEFT,
                buff=0.3
            )
        )

        # Create axes for sine graph (on the right side)
        sine_axes = Axes(
            x_range=[0, 2.5 * PI, PI / 2],
            y_range=[-1.5, 1.5, 0.5],
            x_length=2 * PI,
            y_length=4,
            axis_config={"color": BLUE_D, "stroke_width": 2},
            tips=False,
        ).shift(RIGHT * 2.5)

        # Add x-axis labels
        x_labels = VGroup(
            MathTex(r"\pi/2", font_size=20).next_to(sine_axes.c2p(PI / 2, 0), DOWN, buff=0.15),
            MathTex(r"\pi", font_size=20).next_to(sine_axes.c2p(PI, 0), DOWN, buff=0.15),
            MathTex(r"3\pi/2", font_size=20).next_to(sine_axes.c2p(3 * PI / 2, 0), DOWN, buff=0.15),
            MathTex(r"2\pi", font_size=20).next_to(sine_axes.c2p(2 * PI, 0), DOWN, buff=0.15)
        )

        sine_axes_label = MathTex(r"\sin(\theta)", color=WHITE, font_size=28)
        sine_axes_label.next_to(sine_axes, UP, buff=0.2)

        # Point on sine graph
        sine_point = always_redraw(
            lambda: Dot(
                sine_axes.c2p(theta.get_value(), np.sin(theta.get_value())),
                color=RED,
                radius=0.08
            )
        )

        # Connection line from circle to sine graph
        connection_line = always_redraw(
            lambda: DashedLine(
                circle_axes.c2p(np.cos(theta.get_value()), np.sin(theta.get_value())),
                sine_axes.c2p(theta.get_value(), np.sin(theta.get_value())),
                color=GRAY,
                stroke_width=1,
                stroke_opacity=0.5,
                dash_length=0.1
            )
        )

        #Traced path for sine curve
        sine_curve = TracedPath(
            sine_point.get_center,
            stroke_color=WHITE,
            stroke_width=3,
            dissipating_time=None,
        )

        final_text = MathTex(r"\sin(\theta) = \text{y-coordinate on Unit Circle}", font_size=36, color = WHITE).to_edge(DOWN)

        # Animation sequence

        # 1. Circle axes fade in
        self.play(
            FadeIn(circle_axes),
            run_time=0.4
        )

        # 2. Unit circle and label appear
        self.play(
            Create(unit_circle),
            FadeIn(circle_label),
            run_time=0.8
        )

        # 3. Radius line and circle point appear
        self.play(
            Create(radius_line),
            FadeIn(circle_point),
            Create(sin_label),
            run_time=0.4
        )

        # 4. Begin theta rotation - show arc and label
        self.play(
            Create(theta_arc),
            FadeIn(projection_line),
            FadeIn(y_axis_point),
            run_time=0.5
        )

        # 5. Start rotating theta
        self.play(
            FadeIn(theta_label),
            theta.animate.set_value(PI / 6),
            run_time=0.6,
            rate_func=linear
        )

        # 6. Shift attention to right side - introduce sine axes
        self.play(
            Create(sine_axes),
            FadeIn(x_labels),
            FadeIn(sine_axes_label),
            run_time=0.5
        )
        self.add(connection_line, sine_curve, sine_point)

        # 10. Continue rotation to PI, drawing the sine curve in real time
        self.play(
            theta.animate.set_value(PI),
            run_time=1.5,
            rate_func=linear
        )

        # 11. Show final mathematical takeaway
        self.play(
            FadeIn(final_text),
            run_time=0.5
        )
        self.wait(0.3)

        self.play(
            theta.animate.set_value(2 * PI),
            run_time=1.7,
            rate_func=linear
        )

        # Fade out unit circle elements, keep sin graph
        self.play(
            FadeOut(circle_axes),
            FadeOut(unit_circle),
            FadeOut(circle_label),
            FadeOut(radius_line),
            FadeOut(circle_point),
            FadeOut(theta_arc),
            FadeOut(theta_label),
            FadeOut(projection_line),
            FadeOut(y_axis_point),
            FadeOut(sin_label),
            FadeOut(connection_line),
            FadeOut(final_text),
            run_time=0.6
        )

        # Reset theta to 0 for integration demo
        theta.set_value(0)

        #Create integral expression
        integral_expr = MathTex(
            r"\int_0^x \sin(\theta) \, d\theta",
            font_size = 48,
            color = WHITE
        ).shift(LEFT * 3.5 + UP * 1)

        #Create result expression (will update)
        result_label = always_redraw(
            lambda: MathTex(
                r"= 1 - \cos(x) = ",
                f"{1 - np.cos(theta.get_value()):.2f}",
                font_size=36,
                color=WHITE
            ).next_to(integral_expr, DOWN, buff=0.5)
        )

        # Create the area under curve (accumulating region)
        area_under_curve = always_redraw(
            lambda: sine_axes.get_area(
                sine_axes.plot(lambda t: np.sin(t), x_range=[0, theta.get_value()]),
                x_range = [0, theta.get_value()],
                color = BLUE,
                opacity=0.4
            ) if theta.get_value() > 0.01 else VGroup()
        )

        # Vertical market at current x position
        vertical_marker = always_redraw(
            lambda: Line(
                sine_axes.c2p(theta.get_value(), 0),
                sine_axes.c2p(theta.get_value(), np.sin(theta.get_value())),
                color = YELLOW,
                stroke_width = 3
            ) if theta.get_value() > 0.01 else VGroup()
        )

        # At the end, show the limit conclusion
        final_limit = MathTex(
            r"\int_0^{2\pi} \sin(\theta) \, d\theta = 0",
            font_size=48,
            color=GREEN
        ).move_to(integral_expr.get_center()).shift(DOWN * 0.8)

        # Animation sequence 2

        # Fade in integral
        self.play(
            FadeIn(integral_expr),
            FadeIn(result_label),
            run_time=0.6
        )
        
        # Add area and marker
        self.add(area_under_curve, vertical_marker)

        # Animate the itnegration from 0 to 2pi
        self.play(
            theta.animate.set_value(2 * PI),
            run_time = 2.8,
            rate_func = linear
        )

        # Hold at end
        self.wait(0.5)

       # Transform integral expression into final limit smoothly
        self.play(
            FadeOut(result_label),
            ReplacementTransform(integral_expr, final_limit),
            run_time=0.5
        )
        self.wait(0.5)

        # End and fade everything out
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=0.5
        )


# Example subclass usage
class SinCalcDemo(SineVProjIntegral):
    def construct(self):
        super().construct()

