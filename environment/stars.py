
"""
Stars module.

Creates twinkling stars that gradually appear during
twilight and disappear during sunrise.
"""

import pygame
import math


class Stars:
    """Manages the appearance and twinkling of nighttime stars."""

    def __init__(self, screen):
        """Initialize the star positions and transparent drawing layer."""

        self.screen = screen

        # Store each star's position, radius, phase, and twinkle speed.
        # Format: (x, y, radius, phase, speed)
        self.stars = [
            (70, 45, 2, 0.2, 1.5),
            (150, 100, 1, 1.4, 2.0),
            (235, 55, 2, 2.1, 1.2),
            (330, 115, 1, 0.7, 2.3),
            (405, 35, 2, 2.8, 1.7),
            (475, 75, 1, 1.1, 2.1),
            (545, 45, 2, 0.5, 1.4),
            (575, 180, 1, 2.4, 1.8),
            (735, 45, 2, 1.8, 1.3),
            (780, 95, 1, 0.4, 2.2),
            (850, 150, 2, 2.5, 1.6),
            (930, 40, 1, 1.2, 2.4),
            (1010, 105, 2, 0.9, 1.5),
            (1060, 65, 1, 2.2, 2.0)
        ]

        # Create a transparent surface for drawing stars.
        self.star_layer = pygame.Surface(
            self.screen.get_size(),
            pygame.SRCALPHA
        )

    def get_visibility(self, elapsed_time):
        """Calculate how visible the stars should be during the day-night cycle."""

        # Keep the stars synchronized with the 100-second cycle.
        cycle_time = elapsed_time % 100

        # Stars are invisible during daytime and sunset.
        if cycle_time < 45:
            return 0

        # Gradually make stars appear during twilight.
        elif cycle_time < 60:
            return (cycle_time - 45) / 15

        # Stars remain fully visible at night.
        elif cycle_time < 85:
            return 1

        # Gradually hide stars during sunrise.
        else:
            return (100 - cycle_time) / 15

    def draw(self, elapsed_time):
        """Draw twinkling stars with gradually changing visibility."""

        # Calculate the overall visibility of the stars.
        visibility = self.get_visibility(elapsed_time)

        # Clear the previous frame's star drawings.
        self.star_layer.fill((0, 0, 0, 0))

        # Don't draw stars when they are completely invisible.
        if visibility <= 0:
            return

        # Draw every star.
        for x, y, radius, phase, speed in self.stars:

            # Calculate the star's changing brightness.
            twinkle = (
                math.sin(elapsed_time * speed + phase) + 1
            ) / 2

            # Combine twinkling brightness with overall visibility.
            alpha = int(
                (200 + 55 * twinkle) * visibility
            )

            # Draw a warm-white star.
            pygame.draw.circle(
                self.star_layer,
                (255, 250, 220, alpha),
                (x, y),
                radius
            )

        # Display the stars on the main screen.
        self.screen.blit(self.star_layer, (0, 0))
