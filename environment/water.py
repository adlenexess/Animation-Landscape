"""
Creates and manages the lake in the Lakeside environment.
"""

import pygame
import math


class Water:
    """Draws the lake, shoreline, and water reflections."""

    def __init__(self, screen):
        """Initialize the water object and store the display surface."""

        self.screen = screen

        # Store the screen dimensions
        self.width = screen.get_width()
        self.height = screen.get_height()

        # Define water and shoreline colors
        self.water_color = (65, 145, 175)
        self.shore_color = (190, 165, 105)
        self.reflection_color = (145, 205, 210)

    def draw_shoreline(self):
        """Draw the sandy shoreline along the lake."""

        pygame.draw.polygon(
            self.screen,
            self.shore_color,
            [
                (0, 535),
                (220, 515),
                (430, 530),
                (650, 505),
                (850, 525),
                (1100, 510),
                (1100, self.height),
                (0, self.height)
            ]
        )

    def draw_water(self):
        """Draw the main blue lake surface."""

        pygame.draw.polygon(
            self.screen,
            self.water_color,
            [
                (0, 555),
                (220, 535),
                (430, 550),
                (650, 525),
                (850, 545),
                (1100, 530),
                (1100, self.height),
                (0, self.height)
            ]
        )

    
    def draw_reflections(self, elapsed_time):
        """Animate horizontal light streaks across the lake surface."""

        # Define the starting positions and widths of reflections.
        reflections = [
            (100, 590, 100),
            (300, 615, 150),
            (550, 575, 120),
            (750, 640, 170),
            (950, 585, 90),
            (180, 675, 130),
            (500, 660, 110)
        ]

        # Animate each reflection independently.
        for index, (x, y, base_width) in enumerate(reflections):

            # Create gentle horizontal movement.
            movement = math.sin(elapsed_time * 1.5 + index) * 8

            # Make the reflection gently change its length.
            width_change = math.sin(elapsed_time * 2 + index) * 12

            current_x = int(x + movement)
            current_width = int(base_width + width_change)

            # Draw the shimmering reflection.
            pygame.draw.rect(
                self.screen,
                self.reflection_color,
                (current_x, y, current_width, 4)
            )


    def draw(self, elapsed_time):
          """Draw all lake elements in the correct order."""

          self.draw_shoreline()
          self.draw_water()
          self.draw_reflections(elapsed_time)