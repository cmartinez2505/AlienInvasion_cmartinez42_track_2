"""
Program Name: Survivor vs Monsters (Alien Invasion Project Reskined)
Author: Chris Martinez
Purpose: Manages a single bullet's creation, image, position, and movement.
Starter Code Info: Course starter repository provided by Professor Gabriel Walters.
Date: July 26, 2026
"""


"""Module in charge of creating and updating bullets"""
import pygame
from pygame.sprite import Sprite
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion

class Bullet(Sprite):
    """This class manages a single bullet fired"""
    def __init__(self, game: 'AlienInvasion'):
        """This sets up a bullets image, size, and starting position"""
        super().__init__()
        
        self.screen = game.screen
        self.settings = game.settings

        self.image = pygame.image.load(self.settings.bullet_file)
        self.image = pygame.transform.scale(self.image, 
            (self.settings.bullet_w, self.settings.bullet_h)
            )
        
        self.rect = self.image.get_rect()
        self.rect.midtop = game.ship.rect.midtop
        self.y = float(self.rect.y)

    def update(self):
        """Moves bullets up the screen"""
        self.y -= self.settings.bullet_speed
        self.rect.y = self.y

    def draw_bullet(self):
        """Displays the bullet image on the game screen"""
        self.screen.blit(self.image, self.rect)      