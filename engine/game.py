"""
Main game engine for the Lakeside Animation project.
"""

import pygame

from config import settings
from engine.scene import Scene


class Game:
    """Manages the game window, events, and main loop."""

    def __init__(self):
        """Initialize Pygame and create the game window."""

        pygame.init()

        self.screen = pygame.display.set_mode(
            (settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT)
        )

        pygame.display.set_caption(settings.WINDOW_TITLE)

        self.clock = pygame.time.Clock()

        # Initialize the landscape scene
        self.scene = Scene(self.screen)     

        self.running = True

    def handle_events(self):
        """Handle window events and keyboard input."""

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                self.running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False

    def update(self):
        """Update game objects and animations."""

        pass

    def draw(self):
        """Draw the current scene and update animation timing."""

        elapsed_time = pygame.time.get_ticks() / 1000

        self.scene.draw(elapsed_time)

    def run(self):
        """Execute the main game loop until the user exits."""

        while self.running:

            self.clock.tick(settings.FPS)

            self.handle_events()

            self.update()

            self.draw()

            pygame.display.flip()

        pygame.quit()