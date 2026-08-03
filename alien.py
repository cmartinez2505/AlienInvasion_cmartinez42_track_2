"""
Program Name: Survivor vs Monsters (Alien Invasion Project Reskined)
Author: Chris Martinez
Purpose: Displays the alien on the screen and manages how the alien moves in the game
Starter Code Info: Course starter repository provided by Professor Gabriel Walters.
Date: July 26, 2026
"""

"""Module that manages a single alien's appearance and movement"""
import pygame
from pygame.sprite import Sprite
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_fleet import AlienFleet

class Alien(Sprite):
    """This class manages a single alien"""
    def __init__(self, fleet: 'AlienFleet', x: float, y: float):
        """This sets up a aliens image, size, and starting position"""
        super().__init__()
        self.fleet = fleet
        self.screen = fleet.game.screen
        self.boundaries = fleet.game.screen.get_rect()
        self.settings = fleet.game.settings

        self.image = pygame.image.load(self.settings.alien_file)
        self.image = pygame.transform.scale(self.image, 
            (self.settings.alien_w, self.settings.alien_h)
            )
        
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

        self.y = float(self.rect.y)
        self.x = float(self.rect.x)

    def update(self):
        """Update the alien's position as it moves across or down the screen"""
        temp_speed = self.settings.fleet_speed



        self.x += temp_speed * self.fleet.fleet_direction
        self.rect.x = self.x
        self.rect.y = self.y

    def check_edges(self):
        """Return if the alien has hit either the left or right edge of the screen"""
        return (self.rect.right >= self.boundaries.right or self.rect.left <= self.boundaries.left)
        

    def draw_alien(self):
        """Displays the alien image on the game screen"""
        self.screen.blit(self.image, self.rect)      