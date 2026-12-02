
"""
Sky module.

Creates moving pixel-art clouds and manages
the day-to-night lighting transition.
"""

import pygame


class Sky:
    """Manages clouds and changing lighting conditions."""

    def __init__(self, screen):
        """Initialize the sky, clouds, and lighting overlay."""

        self.screen = screen

        # Cloud color
        self.cloud_color = (235, 245, 250)

        # Store cloud positions and speeds.
        # Format: (x, y, speed)
        self.clouds = [
            (420, 75, 12),
            (680, 125, 9),
            (850, 65, 7)
        ]

        # Width of the complete cloud shape.
        self.cloud_width = 130

        # Create a reusable transparent surface
        # covering the complete animation window.
        self.time_overlay = pygame.Surface(
            self.screen.get_size(),
            pygame.SRCALPHA
        )

    def draw_cloud(self, x, y):
        """Draw one cloud using block-like pixel-art shapes."""

        # Lower cloud section
        pygame.draw.rect(
            self.screen,
            self.cloud_color,
            (x + 15, y + 20, 90, 25)
        )

        # Middle cloud section
        pygame.draw.rect(
            self.screen,
            self.cloud_color,
            (x + 35, y + 5, 60, 40)
        )

        # Left cloud section
        pygame.draw.rect(
            self.screen,
            self.cloud_color,
            (x + 5, y + 20, 35, 25)
        )

        # Right cloud section
        pygame.draw.rect(
            self.screen,
            self.cloud_color,
            (x + 85, y + 20, 35, 25)
        )

    def draw_time_transition(self, elapsed_time):
        """Blend the landscape through day, sunset, twilight, and night."""

        # Define the repeating cycle duration.
        cycle_duration = 100

        # Calculate the current position in the cycle.
        cycle_time = elapsed_time % cycle_duration

        # Default lighting: normal daytime.
        overlay_color = (0, 0, 0)
        overlay_alpha = 0

        # DAY: 0–25 seconds.
        if cycle_time < 25:
            overlay_color = (0, 0, 0)
            overlay_alpha = 0

        # SUNSET: 25–45 seconds.
        elif cycle_time < 45:

            # Calculate sunset progress from 0 to 1.
            progress = (cycle_time - 25) / 20

            # Warm orange sunset color.
            overlay_color = (255, 110, 55)

            # Gradually increase the orange tint.
            overlay_alpha = int(progress * 75)

        # TWILIGHT: 45–60 seconds.
        elif cycle_time < 60:

            # Calculate twilight progress from 0 to 1.
            progress = (cycle_time - 45) / 15

            # Starting and ending colors.
            sunset_color = (255, 110, 55)
            night_color = (15, 25, 75)

            # Gradually blend orange into dark blue.
            overlay_color = tuple(
                int(
                    sunset_color[i]
                    + (night_color[i] - sunset_color[i]) * progress
                )
                for i in range(3)
            )

            # Gradually increase darkness.
            overlay_alpha = int(75 + (155 - 75) * progress)

        # NIGHT: 60–85 seconds.
        elif cycle_time < 85:

            # Deep blue nighttime lighting.
            overlay_color = (15, 25, 75)
            overlay_alpha = 155

        # DAWN: 85–100 seconds.
        else:

            # Calculate dawn progress from 0 to 1.
            progress = (cycle_time - 85) / 15

            # Gradually remove the nighttime darkness.
            overlay_color = (15, 25, 75)
            overlay_alpha = int(155 * (1 - progress))

        # Apply the calculated transparent color.
        self.time_overlay.fill(
            (*overlay_color, overlay_alpha)
        )

        # Blend the lighting over the complete landscape.
        self.screen.blit(self.time_overlay, (0, 0))

    
    def draw(self, elapsed_time):
        """Draw clouds moving smoothly across the sky."""

        screen_width = self.screen.get_width()

        for start_x, y, speed in self.clouds:

            # Calculate cloud position using a smooth repeating path.
            travel_distance = screen_width + self.cloud_width

            x = (
                start_x + elapsed_time * speed
            ) % travel_distance - self.cloud_width

            # Draw the cloud at its current position.
            self.draw_cloud(int(x), y)
