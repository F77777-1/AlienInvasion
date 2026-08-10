
"""
Alien Invasion - Ship
Author: Fatima Mustafa
Purpose: Create the player's ship and control its movement.
Starter code: Project based on Python Crash Course by Eric Matthes.
Date: August 9, 2026
"""

import pygame


class Ship:
    """Create the player's ship."""

    def __init__(self, screen):
        """Set up the ship."""
        self.screen = screen

        # Create a simple rectangle for the ship.
        self.image = pygame.Surface((50, 50))
        self.image.fill((0, 255, 0))

        # Put the ship on the left side of the screen.
        self.rect = self.image.get_rect()
        self.rect.left = 50
        self.rect.centery = screen.get_height() // 2

        # Movement settings.
        self.moving_up = False
        self.moving_down = False

    def update(self):
        """Move the ship up or down."""
        if self.moving_up and self.rect.top > 0:
            self.rect.y -= 5

        if self.moving_down and self.rect.bottom < self.screen.get_height():
            self.rect.y += 5

    def draw(self):
        """Draw the ship on the screen."""
        self.screen.blit(self.image, self.rect)

