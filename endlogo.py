from manim import *

# Normal version
class LogoOutro(Scene):
    def construct(self):
        # Load the logo image
        logo = ImageMobject('/Users/carlemerson1/Projects/EMT Media/Images/Logos/logo-mark.png')
        logo.scale(1.2)
        
        # Create a circular mask for the logo
        circle_mask = Circle(radius=1.5, color=WHITE, fill_opacity=1)
        circle_mask.move_to(logo.get_center())
        
        # Position logo
        logo.shift(UP * 0.5)
        
        # Create the tagline with better wording options
        tagline_options = [
            "Understand the Essence of Mathematics",
            "Discover the Beauty of Mathematics",
            "Explore Mathematics Visually",
            "Where Math Becomes Clear",
            "Mathematics, Illuminated"
        ]
        
        # Using the first option - you can change this
        tagline = Text(
            "Emerson Math Tutoring",
            font_size=32,
            font="Charter",
            color=WHITE,
            weight=NORMAL
        )
        tagline.next_to(logo, DOWN, buff=1.2)
        
        # Optional: Add a subtle geometric background element
        background_circle = Circle(
            radius=2.2,
            stroke_color=BLUE,
            stroke_width=2,
            stroke_opacity=0.5,
            fill_opacity=0
        )
        background_circle.move_to(logo.get_center())
        
        # Animation sequence
        
        # Fade in the background circle
        self.play(
            Create(background_circle),
            run_time=1.0
        )
        
        # Logo fades in with a slight scale effect
        logo.scale(0.8)
        self.play(
            FadeIn(logo, scale=1.2),
            run_time=1.0
        )
        
        # Tagline writes in
        self.play(
            Write(tagline),
            run_time=1.0
        )
        
        # Hold for viewing
        self.wait(2.0)
        
        # Fade everything out
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=1.0
        )

# Minimalist version
class LogoOutroMinimal(Scene):
    """Simpler, faster version"""
    def construct(self):
        self.camera.background_color = BLACK
        
        # Logo
        logo = ImageMobject('/Users/carlemerson1/Projects/EMT Media/Images/Logos/logo-mark.png')
        logo.scale(1.2).shift(UP * 0.5)
        
        # Tagline
        tagline = Text(
            "Understand the Essence of Mathematics",
            font_size=32,
            color=WHITE
        ).next_to(logo, DOWN, buff=0.8)
        
        # Simple fade in
        self.play(
            FadeIn(logo),
            FadeIn(tagline),
            run_time=1.5
        )
        
        self.wait(2.5)
        
        # Fade out
        self.play(
            FadeOut(logo),
            FadeOut(tagline),
            run_time=1.0
        )

# Elegant version
class LogoOutroElegant(Scene):
    """More polished version with animations"""
    def construct(self):
        self.camera.background_color = BLACK
        
        # Logo with circular frame
        logo = ImageMobject('/Users/carlemerson1/Projects/EMT Media/Images/Logos/logo-mark.png')
        logo.scale(1.5)
        
        # Create decorative elements
        outer_ring = Circle(radius=2.0, stroke_color=TEAL, stroke_width=3)
        inner_ring = Circle(radius=1.8, stroke_color=BLUE, stroke_width=2, stroke_opacity=0.6)
        
        logo_group = VGroup(outer_ring, inner_ring, logo)
        logo_group.shift(UP * 0.5)
        
        # Tagline with accent
        tagline = Text(
            "Understand the Essence of Mathematics",
            font_size=36,
            color=WHITE,
            weight=BOLD
        )
        tagline.next_to(logo_group, DOWN, buff=1.0)
        
        # Accent line
        accent_line = Line(LEFT * 2, RIGHT * 2, color=TEAL, stroke_width=2)
        accent_line.next_to(tagline, UP, buff=0.3)
        
        # Animations
        # Rings appear
        self.play(
            Create(outer_ring),
            Create(inner_ring),
            run_time=1.2
        )
        
        # Logo fades in
        self.play(
            FadeIn(logo),
            run_time=0.8
        )
        
        # Accent line draws
        self.play(
            Create(accent_line),
            run_time=0.6
        )
        
        # Tagline appears
        self.play(
            Write(tagline),
            run_time=1.5
        )
        
        self.wait(2.5)
        
        # Fade all
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=1.0
        )

# Subclass usage examples

class LogoOutroNormal(LogoOutro):
    def construct(self):
        super().construct()

class LogoOutroMin(LogoOutroMinimal):
    def construct(self):
        super().construct()

class LogoOutroPolished(LogoOutroElegant):
    def construct(self):
        super().construct()
