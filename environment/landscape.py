
"""
Creates the background landscape for the Lakeside world.

Handles the sky, animated sun, moon, mountains, and distant hills.
"""

import pygame
import math


class Landscape:
    """Draws and animates the celestial bodies and landscape."""

    def __init__(self, screen):
        """Initialize the landscape and store the display surface."""

        self.screen = screen

        self.width = screen.get_width()
        self.height = screen.get_height()

        # Base sky color used for the moon's crescent cutout.
        self.sky_color = (135, 206, 235)

        # Celestial body positions.
        self.sun_x = 820
        self.moon_x = 600

        # Pre-generate a smooth moon glow texture.
        self.moon_glow_surface = self.create_moon_glow()

    def create_moon_glow(self):
        """Generate a smooth radial gradient for the moon's glow."""

        # Create a transparent square surface.
        size = 300
        radius = size // 2

        glow_surface = pygame.Surface(
            (size, size),
            pygame.SRCALPHA
        )

        # Calculate the transparency of every pixel.
        for y in range(size):
            for x in range(size):

                dx = x - radius
                dy = y - radius

                distance_squared = dx * dx + dy * dy

                # Ignore pixels outside the glow radius.
                if distance_squared >= radius * radius:
                    continue

                distance = math.sqrt(distance_squared)

                # Gradually reduce brightness toward the edges.
                fade = 1 - (distance / radius)

                alpha = int(110 * fade * fade)

                # Apply a soft blue-white colour.
                glow_surface.set_at(
                    (x, y),
                    (165, 195, 255, alpha)
                )

        return glow_surface


    def draw_moon_glow(self, center):
        """Display the pre-generated radial moon glow."""
        # Position the glow around the moon.
        glow_rect = self.moon_glow_surface.get_rect(
            center=center
        )

        # Blend the transparent glow onto the screen.
        self.screen.blit(
            self.moon_glow_surface,
            glow_rect
        )


    def draw_sky(self):
        """Draw the base daytime sky."""

        self.screen.fill(self.sky_color)

    def draw_sun(self, cycle_time):
        """Animate the sun setting and rising."""

        sun_y = None

        # DAY: Keep the sun high in the sky.
        if cycle_time < 25:
            sun_y = 90

        # SUNSET: Move the sun down below the horizon.
        elif cycle_time < 45:

            progress = (cycle_time - 25) / 20

            sun_y = int(90 + progress * 340)

        # SUNRISE: Bring the sun back above the horizon.
        elif cycle_time >= 85:

            progress = (cycle_time - 85) / 15

            sun_y = int(430 - progress * 340)

        # The sun is not visible during twilight and night.
        if sun_y is not None:

            pygame.draw.rect(
                self.screen,
                (255, 220, 120),
                (self.sun_x, sun_y, 90, 90)
            )


    def draw_moon(self, cycle_time):
        """Draw the bright crescent moon with its soft radial glow."""

        moon_y = None

        # TWILIGHT: Moon gradually rises.
        if 45 <= cycle_time < 60:
            progress = (cycle_time - 45) / 15
            moon_y = int(430 - progress * 320)

        # NIGHT: Moon stays high.
        elif 60 <= cycle_time < 85:
            moon_y = 110

        # DAWN: Moon gradually sets.
        elif 85 <= cycle_time < 100:
            progress = (cycle_time - 85) / 15
            moon_y = int(110 + progress * 320)

        if moon_y is not None:

            # Calculate the centre of the moon.
            moon_center = (
                self.moon_x + 45,
                moon_y + 45
            )

            # Calculate the crescent cutout position.
            cutout_center = (
                moon_center[0] + 20,
                moon_center[1] - 25
            )

            # Sample the existing background colour.
            # This prevents an unwanted blue patch.
            background_color = self.screen.get_at(
                cutout_center
            )[:3]

            # Draw the soft glow first.
            self.draw_moon_glow(moon_center)

            # Draw the bright ivory moon.
            pygame.draw.circle(
                self.screen,
                (255, 255, 245),
                moon_center,
                40
            )

            # Draw the crescent shadow.
            pygame.draw.circle(
                self.screen,
                background_color,
                cutout_center,
                35
            )


    def draw_mountains(self):
        """Draw layered mountains in the background."""

        pygame.draw.polygon(
            self.screen,
            (105, 145, 160),
            [
                (0, 420),
                (200, 180),
                (400, 420)
            ]
        )

        pygame.draw.polygon(
            self.screen,
            (90, 130, 150),
            [
                (250, 420),
                (520, 210),
                (790, 420)
            ]
        )

        pygame.draw.polygon(
            self.screen,
            (115, 150, 160),
            [
                (650, 420),
                (900, 190),
                (1100, 420)
            ]
        )

    def draw_hills(self):
        """Draw green hills in front of the mountains."""

        pygame.draw.ellipse(
            self.screen,
            (75, 130, 85),
            (-150, 350, 800, 350)
        )

        pygame.draw.ellipse(
            self.screen,
            (55, 115, 75),
            (450, 380, 850, 400)
        )


    def draw(self, elapsed_time):
        """Draw the landscape and keep the rising moon behind hills."""
        # Calculate the current animation cycle.
        cycle_time = elapsed_time % 100

        # Draw the daytime sky.
        self.draw_sky()

        # Draw the moving sun.
        self.draw_sun(cycle_time)

        # Draw the early moonrise behind the landscape.
        if 45 <= cycle_time < 55:
            self.draw_moon(cycle_time)

        # Draw mountains and hills in front of the moon.
        self.draw_mountains()
        self.draw_hills()
