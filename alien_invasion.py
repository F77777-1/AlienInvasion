
"""
Alien Invasion
Author: Fatima Mustafa
Purpose: Run the Alien Invasion game with a ship, lasers, aliens,
lives, score, high score, and a Play button.
Starter code: Project based on Python Crash Course by Eric Matthes.
Date: August 9, 2026
"""

from pathlib import Path

import pygame

from ship import Ship
from laser import Laser
from alien import Alien
from game_stats import GameStats
from game_hud import GameHUD
from button import Button


# Find the folder containing this program.
PROJECT_FOLDER = Path(__file__).parent


def create_aliens(screen):
    """Create the alien fleet."""
    aliens = []

    for y_position in range(100, 700, 100):
        alien = Alien(screen, y_position)
        aliens.append(alien)

    return aliens


def main():
    """Start the Alien Invasion game."""
    pygame.init()

    screen = pygame.display.set_mode((1200, 800))
    pygame.display.set_caption("Alien Invasion")

    clock = pygame.time.Clock()

    stats = GameStats()
    ship = Ship(screen)
    hud = GameHUD(screen, stats)
    play_button = Button(screen)

    lasers = []
    aliens = []

    # The game starts on the Play screen.
    game_active = False

    running = True

    while running:
        clock.tick(60)

        # Check for events.
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            # Check for mouse clicks.
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_position = pygame.mouse.get_pos()

                if not game_active and play_button.clicked(mouse_position):
                    game_active = True

                    stats.lives = 3
                    stats.score = 0

                    ship = Ship(screen)
                    lasers = []
                    aliens = create_aliens(screen)

                    pygame.mouse.set_visible(False)

            # Check keyboard events while playing.
            if game_active:

                if event.type == pygame.KEYDOWN:

                    if event.key == pygame.K_UP:
                        ship.moving_up = True

                    if event.key == pygame.K_DOWN:
                        ship.moving_down = True

                    if event.key == pygame.K_SPACE:
                        new_laser = Laser(screen, ship)
                        lasers.append(new_laser)

                if event.type == pygame.KEYUP:

                    if event.key == pygame.K_UP:
                        ship.moving_up = False

                    if event.key == pygame.K_DOWN:
                        ship.moving_down = False

        if game_active:

            # Update the ship.
            ship.update()

            # Update the lasers.
            for laser in lasers:
                laser.update()

            # Remove lasers that leave the screen.
            for laser in lasers[:]:
                if laser.rect.left > screen.get_width():
                    lasers.remove(laser)

            # Update the aliens.
            for alien in aliens:
                alien.update()

            # Check for laser and alien collisions.
            for laser in lasers[:]:
                for alien in aliens[:]:

                    if laser.rect.colliderect(alien.rect):
                        lasers.remove(laser)
                        aliens.remove(alien)

                        stats.score += 10

                        if stats.score > stats.high_score:
                            stats.high_score = stats.score

                        break

            # Create a new fleet if all aliens are destroyed.
            if len(aliens) == 0:
                aliens = create_aliens(screen)

            # Check if an alien hits the ship.
            alien_hit_ship = False

            for alien in aliens:
                if alien.rect.colliderect(ship.rect):
                    alien_hit_ship = True
                    break

            if alien_hit_ship:
                stats.lives -= 1
                aliens = create_aliens(screen)
                ship = Ship(screen)

            # Check if an alien reaches the left edge.
            alien_reached_left = False

            for alien in aliens:
                if alien.rect.left <= 0:
                    alien_reached_left = True
                    break

            if alien_reached_left:
                stats.lives -= 1
                aliens = create_aliens(screen)
                ship = Ship(screen)

            # End the game when all lives are lost.
            if stats.lives <= 0:
                game_active = False
                pygame.mouse.set_visible(True)

        # Draw the background.
        screen.fill((0, 0, 0))

        if game_active:

            ship.draw()

            for laser in lasers:
                laser.draw()

            for alien in aliens:
                alien.draw()

            hud.draw()

        else:
            play_button.draw()
            hud.draw()

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()

