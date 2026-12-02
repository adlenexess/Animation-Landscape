
"""
Particle effects module.

Creates animated glowing fireflies for the Lakeside environment.
"""

import pygame
import math


class Fireflies:
    """Manages glowing particles floating around the landscape."""

    def __init__(self, screen):
        """Initialize firefly positions, colors, and glow effects."""

        self.screen = screen

        # Store the initial positions and animation phases.
        self.particles = [
            (400, 350, 0.0),
            (500, 420, 1.2),
            (600, 500, 2.4),
            (750, 400, 3.6),
            (850, 550, 4.8),
            (450, 520, 5.5),
            (680, 320, 2.0),
            (950, 470, 3.0)
        ]

        # Define the firefly colors.
        self.glow_color = (255, 235, 130, 45)
        self.core_color = (255, 245, 170)

        # Create a transparent surface for the glowing halo.
        self.glow_surface = pygame.Surface(
            (24, 24),
            pygame.SRCALPHA
        )

        pygame.draw.circle(
            self.glow_surface,
            self.glow_color,
            (12, 12),
            11
        )

    def draw(self, elapsed_time):
        """Draw glowing fireflies with gentle floating movement."""

        for x, y, phase in self.particles:

            # Calculate gentle vertical floating movement.
            float_offset = math.sin(
                elapsed_time * 1.2 + phase
            ) * 8

            # Calculate the changing brightness.
            brightness = (
                math.sin(elapsed_time * 2 + phase) + 1
            ) / 2

            # Draw the glowing halo.
            self.screen.blit(
                self.glow_surface,
                (int(x - 12), int(y + float_offset - 12))
            )

            # Draw the bright center of the firefly.
            if brightness > 0.25:
                pygame.draw.circle(
                    self.screen,
                    self.core_color,
                    (int(x), int(y + float_offset)),
                    2
                )
