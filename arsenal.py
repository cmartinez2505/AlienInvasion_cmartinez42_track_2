"""
Program Name: Survivor vs Monsters (Alien Invasion Project Reskined)
Author: Chris Martinez
Purpose: Manages the weapon system, creating, updating, drawing, and cleaning up bullets fired by the character.
Starter Code Info: Course starter repository provided by Professor Gabriel Walters.
Date: July 26, 2026
"""


"""Module to manage the bullets fired by the ship"""
import pygame
from typing import TYPE_CHECKING
from bullet import Bullet

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion
    

class Arsenal:
    """This class handles creating, updating, and removing bullets"""
    def __init__(self, game: 'AlienInvasion'):
        """Set up the weapon system and holds them"""
        self.game = game
        self.settings = game.settings
        self.arsenal = pygame.sprite.Group()

    def update_arsenal(self):
        """Move the bullets up and remove them"""
        self.arsenal.update()
        self._remove_bullets_offscreen()

    def _remove_bullets_offscreen(self):
        """Delete the bullets that leave on top of the screen"""
        for bullet in self.arsenal.copy():
            if bullet.rect.bottom <= 0:
                self.arsenal.remove(bullet)


    def draw(self):
        """Display the active bullets on the screen"""
        for bullet in self.arsenal:
            bullet.draw_bullet()  

    def fire_bullet(self):
        """Creates a new bullet under limit"""
        if len(self.arsenal) < self.settings.bullet_amount:
            new_bullet = Bullet(self.game)
            self.arsenal.add(new_bullet)
            return True     
        return False