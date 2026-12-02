"""
Application entry point for Lakeside Animation.
"""

from engine.game import Game


def main():
    """Create and run the game application."""

    game = Game()
    game.run()


if __name__ == "__main__":
    main()