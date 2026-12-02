"""
Manages the visual elements of the Lakeside scene.
"""

from environment.landscape import Landscape
from environment.water import Water
from environment.tree import Tree
from environment.particles import Fireflies
from environment.sky import Sky


class Scene:
    """Coordinates the drawing of all environment elements."""

    def __init__(self, screen):
        """Initialize the scene and its environment objects."""

        self.landscape = Landscape(screen)
        self.water = Water(screen)
        self.tree = Tree(screen)
        self.fireflies = Fireflies(screen)
        self.sky = Sky(screen)

    
    
    def draw(self, elapsed_time):
        """Draw the environment with the correct lighting and firefly timing."""

        # Draw the background, mountains, and hills.
        self.landscape.draw(elapsed_time)

        # Draw the moving clouds.
        self.sky.draw(elapsed_time)

        # Draw the lake and animated reflections.
        self.water.draw(elapsed_time)

        # Draw the tree and swinging seat.
        self.tree.draw(elapsed_time)

        # Apply day, sunset, twilight, and night lighting.
        self.sky.draw_time_transition(elapsed_time)

        # Calculate the current position in the 100-second cycle.
        cycle_time = elapsed_time % 100

        # Show fireflies only during twilight and nighttime.
        if 45 <= cycle_time < 85:
            self.fireflies.draw(elapsed_time)

