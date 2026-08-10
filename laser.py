
"""
Alien Invasion - Laser
Author: Fatima Mustafa
Purpose: Create the laser that is fired from the player's ship.
Starter code: Project based on Python Crash Course by Eric Matthes.
Date: August 9, 2026
"""

import pygame


class Laser:
    """Create a laser that moves from left to right."""

    def __init__(self, screen, ship):
        """Set up the laser."""
        self.screen = screen

        # Create a small red rectangle for the laser.
        self.image = pygame.Surface((20, 5))
        self.image.fill((255, 0, 0))

        # Start the laser at the ship's right side.
        self.rect = self.image.get_rect()
        self.rect.left = ship.rect.right
        self.rect.centery = ship.rect.centery

        # Laser movement speed.
        self.speed = 10

    def update(self):
        """Move the laser to the right."""
        self.rect.x += self.speed

    def draw(self):
        """Draw the laser on the screen."""
        self.screen.blit(self.image, self.rect)
