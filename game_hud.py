
"""
Alien Invasion - Game HUD
Author: Fatima Mustafa
Purpose: Display the player's score, high score, and lives.
Starter code: Project based on Python Crash Course by Eric Matthes.
Date: August 9, 2026
"""

import pygame


class GameHUD:
    """Display information about the current game."""

    def __init__(self, screen, stats):
        """Set up the HUD."""
        self.screen = screen
        self.stats = stats

        # Create the font used for the HUD.
        self.font = pygame.font.SysFont(None, 36)

    def draw(self):
        """Draw the score, high score, and lives."""
        score_text = f"Score: {self.stats.score}"
        high_score_text = f"High Score: {self.stats.high_score}"
        lives_text = f"Lives: {self.stats.lives}"

        score_image = self.font.render(
            score_text, True, (255, 255, 255)
        )

        high_score_image = self.font.render(
            high_score_text, True, (255, 255, 255)
        )

        lives_image = self.font.render(
            lives_text, True, (255, 255, 255)
        )

        # Draw the score in the top-left corner.
        self.screen.blit(score_image, (20, 20))

        # Draw the high score in the top-center.
        self.screen.blit(high_score_image, (500, 20))

        # Draw the lives in the top-right corner.
        self.screen.blit(lives_image, (1050, 20))

