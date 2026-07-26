"""
Program Name: Survivor vs Monsters (Alien Invasion Project)
Author: Chris Martinez
Purpose: Manages the player character's avatar, position, movement logic, and weapon firing.
Starter Code Info: Course starter repository provided by Professor Gabriel Walters.
Date: July 26, 2026
"""


"""Module that creates the players character"""
import pygame
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion
    from arsenal import Arsenal

class Ship:
    """The class to manage everything about the players avatar"""
    
    def __init__(self, game: 'AlienInvasion', arsenal: 'Arsenal'):
        """Set up the characters starting position, image, and size"""
        self.game = game
        self.settings = game.settings
        self.screen = game.screen 
        self.boundaries = self.screen.get_rect()

        self.image = pygame.image.load(self.settings.ship_file)
        self.image = pygame.transform.scale(self.image, 
            (self.settings.ship_w, self.settings.ship_h)
            )
        
        self.rect = self.image.get_rect()
        self._center_ship()
        self.moving_right = False
        self.moving_left = False
        self.arsenal = arsenal

    def _center_ship(self):
        """Places the character back at the bottom center of the screen"""
        self.rect.midbottom = self.boundaries.midbottom
        self.x = float(self.rect.x)

    def update(self):
        """Updating the position of the character"""
        self._update_ship_movement()
        self.arsenal.update_arsenal()

    def _update_ship_movement(self):
        """Move the character based on which keys are held down"""
        temp_speed = self.settings.ship_speed
        if self.moving_right and self.rect.right < self.boundaries.right:
            self.x += temp_speed
        if self.moving_left and self.rect.left > self.boundaries.left:
            self.x -= temp_speed

        self.rect.x = self.x       


    def draw(self):
        """Draws the character on the screen"""
        self.arsenal.draw()
        self.screen.blit(self.image, self.rect)

    def fire(self):
        """Tells the system to shoot a bullet"""
        return self.arsenal.fire_bullet()
    
    # def check_collisions(self, other_group):
    #     """Checks if any alien has run into the player's spaceship and resets its position if it is true"""
    #     if pygame.sprite.spritecollideany(self, other_group):
    #         self._center_ship()
    #         return True
    #     return False
        