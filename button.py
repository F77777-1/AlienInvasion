
"""
Alien Invasion - Play Button
Author: Fatima Mustafa
Purpose: Create a Play button that starts the game.
Starter code: Project based on Python Crash Course by Eric Matthes.
Date: August 9, 2026
"""

import pygame


class Button:
    """Create a Play button."""

    def __init__(self, screen):
        """Set up the Play button."""
        self.screen = screen

        # Button size and position.
        self.rect = pygame.Rect(500, 350, 200, 80)

        # Button color.
        self.color = (0, 150, 0)

        # Button text.
        self.font = pygame.font.SysFont(None, 50)
        self.text_image = self.font.render(
            "PLAY", True, (255, 255, 255)
        )

        # Center the text inside the button.
        self.text_rect = self.text_image.get_rect()
        self.text_rect.center = self.rect.center

    def draw(self):
        """Draw the Play button."""
        pygame.draw.rect(self.screen, self.color, self.rect)
        self.screen.blit(self.text_image, self.text_rect)

    def clicked(self, mouse_position):
        """Check if the Play button was clicked."""
        return self.rect.collidepoint(mouse_position)
