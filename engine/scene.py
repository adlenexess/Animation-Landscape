"""
Manages the visual elements of the Lakeside scene.
"""

from environment.landscape import Landscape
from environment.water import Water
from environment.tree import Tree
from environment.particles import Fireflies
from environment.sky import Sky
from environment.stars import Stars


class Scene:
    """Coordinates the drawing of all environment elements."""

    def __init__(self, screen):
        """Initialize the scene and its environment objects."""

        self.landscape = Landscape(screen)
        self.water = Water(screen)
        self.tree = Tree(screen)
        self.fireflies = Fireflies(screen)
        self.sky = Sky(screen)
        self.stars = Stars(screen)
    
    
    def draw(self, elapsed_time):
        """Draw the environment with the correct lighting and effects."""

        # Draw the landscape, sun, and early moonrise.
        self.landscape.draw(elapsed_time)

        # Draw moving clouds.
        self.sky.draw(elapsed_time)

        # Draw the lake and its regular reflections.
        self.water.draw(elapsed_time)

        # Draw the tree and swinging seat.
        self.tree.draw(elapsed_time)

        # Apply the day-to-night lighting transition.
        self.sky.draw_time_transition(elapsed_time)

        # Calculate the current position in the animation cycle.
        cycle_time = elapsed_time % 100

        # Draw the moon brightly above the lighting overlay.
        if 55 <= cycle_time < 91:
            self.landscape.draw_moon(cycle_time)

        # Draw twinkling stars.
        self.stars.draw(elapsed_time)

        # Draw moonlight reflections over the lake.
        self.water.draw_moonlight_reflection(elapsed_time)

        # Draw fireflies only during twilight and nighttime.
        if 45 <= cycle_time < 85:
            self.fireflies.draw(elapsed_time)