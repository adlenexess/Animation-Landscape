
"""
Tree environment module.

Responsible for drawing the main tree, its foliage,
branches, trunk, and animated wooden swing.
"""

import pygame
import math


class Tree:
    """Manages the tree and its animated swing."""

    def __init__(self, screen):
        """Initialize the tree and store the display surface."""

        self.screen = screen

        # Tree colors
        self.trunk_color = (100, 65, 42)
        self.branch_color = (85, 55, 38)

        # Foliage colors
        self.leaf_colors = [
            (35, 105, 65),
            (45, 125, 70),
            (65, 145, 80),
            (85, 160, 90)
        ]

        # Swing colors
        self.rope_color = (65, 48, 35)
        self.seat_color = (125, 75, 40)

    def draw_trunk(self):
        """Draw the main tree trunk."""

        pygame.draw.polygon(
            self.screen,
            self.trunk_color,
            [
                (120, 550),
                (155, 290),
                (245, 290),
                (285, 550)
            ]
        )

    def draw_branches(self):
        """Draw branches extending from the tree trunk."""

        pygame.draw.line(
            self.screen,
            self.branch_color,
            (185, 340),
            (80, 210),
            24
        )

        pygame.draw.line(
            self.screen,
            self.branch_color,
            (205, 320),
            (340, 190),
            26
        )

    def draw_foliage(self):
        """Draw layered clusters of green leaves."""

        pygame.draw.circle(
            self.screen,
            self.leaf_colors[0],
            (100, 230),
            100
        )

        pygame.draw.circle(
            self.screen,
            self.leaf_colors[1],
            (210, 180),
            120
        )

        pygame.draw.circle(
            self.screen,
            self.leaf_colors[2],
            (320, 235),
            100
        )

        pygame.draw.circle(
            self.screen,
            self.leaf_colors[1],
            (175, 280),
            110
        )

        pygame.draw.circle(
            self.screen,
            self.leaf_colors[3],
            (250, 115),
            65
        )


    def draw_swing(self, elapsed_time):
        """Animate the swing using a pendulum-style movement."""

        # Calculate the swing angle in radians.
        angle = math.sin(elapsed_time * 1.8) * 0.22

        # Define fixed rope attachment points.
        left_anchor = (300, 215)
        right_anchor = (345, 210)

        # Keep both ropes at a constant length.
        rope_length = 260

        # Calculate the moving endpoint of the left rope.
        left_end = (
            int(left_anchor[0] + math.sin(angle) * rope_length),
            int(left_anchor[1] + math.cos(angle) * rope_length)
        )

        # Calculate the moving endpoint of the right rope.
        right_end = (
            int(right_anchor[0] + math.sin(angle) * rope_length),
            int(right_anchor[1] + math.cos(angle) * rope_length)
        )

        # Draw the left rope.
        pygame.draw.line(
            self.screen,
            self.rope_color,
            left_anchor,
            left_end,
            5
        )

        # Draw the right rope.
        pygame.draw.line(
            self.screen,
            self.rope_color,
            right_anchor,
            right_end,
            5
        )

        # Calculate the center position of the swing seat.
        seat_x = (left_end[0] + right_end[0]) // 2
        seat_y = (left_end[1] + right_end[1]) // 2

        # Draw the wooden seat below the rope endpoints.
        pygame.draw.rect(
            self.screen,
            self.seat_color,
            (seat_x - 37, seat_y, 75, 14)
        )

    def draw(self, elapsed_time):
            """Draw the complete tree and its animated swing."""

            self.draw_trunk()
            self.draw_branches()
            self.draw_foliage()
            self.draw_swing(elapsed_time)
