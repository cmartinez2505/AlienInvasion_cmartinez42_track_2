"""
Program Name: Survivor vs Monsters (Alien Invasion Project Reskined)
Author: Chris Martinez
Purpose: Controls on how my alien fleet is created, impacted, and managed throughout the game
Starter Code Info: Course starter repository provided by Professor Gabriel Walters.
Date: July 26, 2026
"""


"""Module for managing the creation, movement, and collision of the alien fleet"""
import pygame
from alien import Alien
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion

    
class AlienFleet:
    """A class to handle spawning, centering, and drawing the enemy fleet"""

    def __init__(self, game: 'AlienInvasion'):
        """Set up the fleet group, tracking its direction and movement speeds"""
        self.game = game
        self.settings = game.settings
        self.fleet = pygame.sprite.Group()
        self.fleet_direction = self.settings.fleet_direction
        self.fleet_drop_speed = self.settings.fleet_drop_speed
        
        self.create_fleet()

    def create_fleet(self):
        """Build the full row of aliens and center them horizontally on the screen"""
        alien_w = self.settings.alien_w
        alien_h = self.settings.alien_h
        screen_w = self.settings.screen_w
        screen_h = self.settings.screen_h

        fleet_w, fleet_h = self.calculate_fleet_size(alien_w, screen_w, alien_h, screen_h)
        x_offset, y_offset = self.calculate_offsets(alien_w, alien_h, screen_w, fleet_w, fleet_h)

        self._create_rectangle_fleet(alien_w, alien_h, fleet_w, fleet_h, x_offset, y_offset)

    def _create_rectangle_fleet(self, alien_w, alien_h, fleet_w, fleet_h, x_offset, y_offset):
        """Loop through rows and columns to create a pattern of a wedge fleet pattern"""
        center_col = fleet_w // 2
        for row in range(fleet_h):
            for col in range(center_col - row, center_col + row + 1):
                if 0 <= col < fleet_w:
                    current_x = (alien_w * 1.3) * col + x_offset
                    current_y = (alien_h * 1.3) * row + y_offset
                    self._create_alien(current_x, current_y)
    
            

    def calculate_offsets(self, alien_w, alien_h, screen_w, fleet_w, fleet_h):
        """Find the empty space around the fleet so we can center it perfectly in the top half of the screen"""
        half_screen = self.settings.screen_h//2
        fleet_horizontal_space = fleet_w * alien_w
        fleet_vertical_space = fleet_h * alien_h
        x_offset = int((screen_w-fleet_horizontal_space)//2)
        y_offset = int((half_screen-fleet_vertical_space)//2)
        return x_offset,y_offset

    def calculate_fleet_size(self, alien_w, screen_w, alien_h, screen_h):
        """How many aliens fit across the screen width and height"""
        fleet_w = 13
        fleet_h = 7

        if fleet_w % 2 == 0:
            fleet_w -= 1

        
        

        return int(fleet_w), fleet_h

    def _create_alien(self, current_x: int, current_y:int):
        """Make a single alien and add it to the fleet group so the game can keep track of it"""
        new_alien = Alien(self, current_x, current_y)

        self.fleet.add(new_alien)

    def _check_fleet_edges(self):
        """Check if any alien has hit the left or right wall. If one does, it makes the whole fleet drop down and turn around"""
        alien: Alien
        for alien in self.fleet:
            if alien.check_edges():
                self._drop_alien_fleet()
                self.fleet_direction *= -1
                break

    def _drop_alien_fleet(self):
        """Move every alien down the screen when the fleet hits a side wall"""
        for alien in self.fleet:
            alien.y += self.fleet_drop_speed

    def update_fleet(self):
        """Check if the fleet needs to drop and turn, then it moves all the aliens forward"""
        self._check_fleet_edges()
        self.fleet.update()

    def draw(self):
        """Go through all the aliens in the fleet and draw each one on the screen"""
        alien: 'Alien'
        for alien in self.fleet:
            alien.draw_alien()  

    def check_collisions(self, arsenal_group):
        """Check for collisions between bullets and aliens in the fleet, deleting both on impact"""
        collisions = pygame.sprite.groupcollide(
            arsenal_group, self.fleet, True, True
        )
        return collisions
    
    def check_fleet_bottom(self):
        """Checks if any alien in the fleet has reached the bottom of the game screen"""
        alien: Alien
        for alien in self.fleet:
            if alien.rect.bottom >= self.settings.screen_h:
                return True
        return False
        

    def check_destroyed_status(self):
        """Check if the entire alien fleet has been destroyed"""
        return not self.fleet