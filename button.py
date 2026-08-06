"""
Program Name: Survivor vs Monsters (Alien Invasion Project)
Author: Chris Martinez
Purpose: Handles custom button so players can click to start the game
Starter Code Info: Course starter repository provided by Professor Gabriel Walters.
Date: August 5, 2026
"""

"""Module to create buttons"""
import pygame
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion

class Button:
    """The class to build buttons on the screen"""
    def __init__(self, game: 'AlienInvasion', msg):
        """This Sets up the button's size, shape, and position"""
        self.game = game
        self.screen = game.screen
        self.boundaries = game.screen.get_rect()
        self.settings = game.settings
        
        self.image = pygame.image.load(self.settings.play_button_image_path).convert_alpha()
        self.rect = self.image.get_rect()
        self.rect.center = self.boundaries.center

        self.image = pygame.image.load(self.settings.play_button_image_path).convert_alpha()
        
        self.image = pygame.transform.scale(
            self.image, (self.settings.button_width, self.settings.button_height))
        
        self.rect = self.image.get_rect()
        self.rect.center = self.boundaries.center
        

    
        
    def draw(self):
        """This draws the button background on the screen"""
        self.screen.blit(self.image, self.rect)
         

    def check_clicked(self, mouse_pos):
        """Return True if the player clicked inside the button"""
        return self.rect.collidepoint(mouse_pos)



