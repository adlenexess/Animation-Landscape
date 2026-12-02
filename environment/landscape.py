
"""
Creates the background landscape for the Lakeside world.

Handles the sky, animated sun, moon, mountains, and distant hills.
"""

import pygame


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
        """Draw the moon rising during twilight and setting at dawn."""

        moon_y = None

        # TWILIGHT: Moon gradually rises.
        if 45 <= cycle_time < 60:
            progress = (cycle_time - 45) / 15
            moon_y = int(430 - progress * 320)

        # NIGHT: Moon stays visible in the upper sky.
        elif 60 <= cycle_time < 85:
            moon_y = 110

        # DAWN: Moon gradually sets.
        elif 85 <= cycle_time < 100:
            progress = (cycle_time - 85) / 15
            moon_y = int(110 + progress * 320)

        if moon_y is not None:

            # Draw the moon as a warm ivory circle.
            pygame.draw.circle(
                self.screen,
                (255, 248, 220),
                (self.moon_x + 45, moon_y + 45),
                40
            )

            # Create the crescent using the base sky colour.
            pygame.draw.circle(
                self.screen,
                (135, 206, 235),
                (self.moon_x + 65, moon_y + 20),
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
        """Draw the complete landscape and animated celestial bodies."""

        # Keep the cycle synchronized with the sky lighting.
        cycle_time = elapsed_time % 100

        # Draw the background.
        self.draw_sky()

        # Draw the sun and moon behind the mountains.
        self.draw_sun(cycle_time)
        self.draw_moon(cycle_time)

        # Draw the landscape in front of the celestial bodies.
        self.draw_mountains()
        self.draw_hills()
