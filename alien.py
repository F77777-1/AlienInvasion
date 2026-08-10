
"""
Alien Invasion - Alien
Author: Fatima Mustafa
Purpose: Create the aliens that move toward the player's ship.
Starter code: Project based on Python Crash Course by Eric Matthes.
Date: August 9, 2026
"""

import pygame


class Alien:
    """Create an alien."""

    def __init__(self, screen, y_position):
        """Set up the alien."""
        self.screen = screen

        # Create a simple purple square for the alien.
        self.image = pygame.Surface((50, 50))
        self.image.fill((180, 0, 180))

        # Put the alien on the right side of the screen.
        self.rect = self.image.get_rect()
        self.rect.right = screen.get_width() - 50
        self.rect.y = y_position

        # Alien movement speed.
        self.speed = 2

    def update(self):
        """Move the alien to the left."""
        self.rect.x -= self.speed

    def draw(self):
        """Draw the alien on the screen."""
        self.screen.blit(self.image, self.rect)

