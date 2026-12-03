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

        # Transparent layer for the moonlight reflection.
        self.moonlight_layer = pygame.Surface(
            (self.width, self.height),
            pygame.SRCALPHA
        )

        # Horizontal centre of the moon.
        # Moon position: 600 + 45 = 645.
        self.moon_reflection_x = 645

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



    def get_moonlight_visibility(self, elapsed_time):
        """Calculate moonlight visibility during the day-night cycle."""

        # Synchronize with the existing 100-second cycle.
        cycle_time = elapsed_time % 100

        # Moonlight gradually appears during twilight.
        if 45 <= cycle_time < 60:
            return (cycle_time - 45) / 15

        # Moonlight remains fully visible at night.
        elif 60 <= cycle_time < 85:
            return 1.0

        # Moonlight gradually disappears during sunrise.
        elif 85 <= cycle_time < 100:
            return (100 - cycle_time) / 15

        # No moonlight during daytime or sunset.
        return 0.0


    def draw_moonlight_reflection(self, elapsed_time):
        """Draw a shimmering trail of moonlight across the lake."""

        # Calculate the moonlight visibility.
        visibility = self.get_moonlight_visibility(elapsed_time)

        # Skip drawing when the moon is not visible.
        if visibility <= 0:
            return

        # Clear the previous frame's moonlight.
        self.moonlight_layer.fill((0, 0, 0, 0))

        # Define horizontal reflection segments.
        # Format: (vertical position, base width)
        reflection_segments = [
            (558, 25),
            (570, 42),
            (582, 30),
            (594, 55),
            (606, 38),
            (618, 65),
            (630, 45),
            (642, 72),
            (654, 48),
            (666, 60),
            (678, 38),
            (690, 52)
        ]

        # Animate each reflection segment independently.
        for index, (y, base_width) in enumerate(reflection_segments):

            # Create gentle horizontal movement.
            movement = math.sin(
                elapsed_time * 1.2 + index * 0.55
            ) * 7

            # Calculate changing brightness.
            twinkle = (
                math.sin(elapsed_time * 2.5 + index * 0.8) + 1
            ) / 2

            # Combine shimmer with moonlight visibility.
            alpha = int(
                (95 + 125 * twinkle) * visibility
            )

            # Make the reflection length change slightly.
            current_width = int(
                base_width * (0.8 + 0.2 * twinkle)
            )

            # Calculate the current horizontal position.
            x = int(
                self.moon_reflection_x
                - current_width / 2
                + movement
            )

            # Draw a silver-blue water reflection.
            pygame.draw.line(
                self.moonlight_layer,
                (190, 225, 255, alpha),
                (x, y),
                (x + current_width, y),
                4
            )

        # Blend the moonlight onto the lake.
        self.screen.blit(
            self.moonlight_layer,
            (0, 0)
        )

    def draw(self, elapsed_time):
          """Draw all lake elements in the correct order."""

          self.draw_shoreline()
          self.draw_water()
          self.draw_reflections(elapsed_time)