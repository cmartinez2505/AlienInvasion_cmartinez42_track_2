"""
Program Name: Survivor vs Monsters (Alien Invasion Project Reskined)
Author: Chris Martinez
Purpose: Handles the core game main game loop, event handling, and screen updates.
Starter Code Info: Forked from the course starter repository provided by Professor Gabriel Walters.
Date: July 26, 2026



Asset Attributions:

Images

Name: Top Down Shooter Character (new_person.png), Author: "freestockimages", https://opengameart.org/content/top-down-shooter-character
Name: File:Pixel art grass image.png (background_2.png), Author: "RayeChellMahela", https://commons.wikimedia.org/wiki/File:Pixel_art_grass_image.png
Name: Virus and Bacteria . Cute cartoon character . Pro PNG () (monster_1.png), Author: "Puwadol Jaturawutthichai", https://www.vecteezy.com/png/17415542-virus-and-bacteria-cute-cartoon-character
Name: Retro Game Bullet Sprite (bullet.png), Author: "No Author Listed", https://www.sprite-ai.art/gallery/retro-game-bullet-sprite-991e
Name: Green play button icon on transparent background PNG (new_button.png), Author: "No Author Listed", https://similarpng.com/green-play-button-icon-on-transparent-background-png/

Sounds

Name: Damage sound effect (impact.mp3), Author: Raclure, https://freesound.org/people/Raclure/sounds/458867/
Name: Retro Gun Shot (retro_bullet.mp3), Author: Jofae, https://freesound.org/people/Jofae/sounds/363698/

Font

Name: Orbitron (Orbitron-Bold.ttf), Author: Matt Mclnerney, https://fonts.google.com/specimen/Orbitron?query=Or&preview.script=Latn


"""


"""Module for managing game behavior"""

import sys
import pygame
from settings import Settings
from game_stats import GameStats
from ship import Ship
from arsenal import Arsenal

from alien import Alien
from alien_fleet import AlienFleet
from time import sleep
from button import Button
from hud import HUD

class AlienInvasion:
    """The class that handles the screen window and the main game loop"""

    def __init__(self):
        """Turns on game engine and prepares the screen window"""
        pygame.init()
        self.settings = Settings()
        self.settings.initialize_dynamic_settings()
        

        self.screen = pygame.display.set_mode(
             (self.settings.screen_w,self.settings.screen_h)
             )
        pygame.display.set_caption(self.settings.window_title)

        self.bg = pygame.image.load(self.settings.bg_file)
        self.bg = pygame.transform.scale(self.bg, 
            (self.settings.screen_w, self.settings.screen_h)
            )
        self.game_stats = GameStats(self)
        self.HUD = HUD(self)
        self.running = True
        self.clock = pygame.time.Clock()

        pygame.mixer.init()
        self.laser_sound = pygame.mixer.Sound(self.settings.laser_sound)
        self.laser_sound.set_volume(0.7)

        self.impact_sound = pygame.mixer.Sound(self.settings.impact_sound)
        self.impact_sound.set_volume(0.7)

        self.ship = Ship(self, Arsenal(self))
        self.alien_fleet = AlienFleet(self)
        self.alien_fleet.create_fleet()
        self.play_button = Button(self, 'Play')
        self.game_active = False

    def run_game(self):
            """The main loop for the game"""
            while self.running:
                self._check_events()
                if self.game_active:
                    self.ship.update()
                    self.alien_fleet.update_fleet()
                    self._check_collisions()
                self._update_screen()
                self.clock.tick(self.settings.FPS)

    def _check_collisions(self):
         """Handles all game collisions"""
         if self.ship.check_collisions(self.alien_fleet.fleet):
             #Will uncomment the self._check_game_status() in milestone 3 and delete self._reset_level()
             self._check_game_status()
            
    #     #Subtract one life if possible

    #     #check collisions for aliens and bottom of screen
         if self.alien_fleet.check_fleet_bottom():
             #will uncomment self._check_game_status() in milestone 3 and will delete self._reset_level()
             self._check_game_status()
        

        #Check collisions of projectiles and aliens
         collisions = self.alien_fleet.check_collisions(self.ship.arsenal.arsenal)
         if collisions:
             self.impact_sound.play()
             self.impact_sound.fadeout(500)
             self.game_stats.update(collisions)
             self.HUD.update_scores()

         if self.alien_fleet.check_destroyed_status():
             self._reset_level()
             self.settings.increase_difficulty()
             #Update game stats level
             self.game_stats.update_level()
             #Update HUD view
             self.HUD.update_level()
            
    def _check_game_status(self):
         """Takes away a life if a alien hits the ship or the ground"""
         if self.game_stats.ships_left > 0:
             self.game_stats.ships_left -=1
             self._reset_level()
             sleep(0.5)
         else:
             self.game_active = False

        
        

    def _reset_level(self):
        """Clears all bullets from the screen"""
        self.ship.arsenal.arsenal.empty()
        self.alien_fleet.fleet.empty()
        self.alien_fleet.create_fleet()    

    def restart_game(self):
        """Reset the game level, center the character, start active play, and hide the mouse cursor"""
        self.settings.initialize_dynamic_settings()
        self.game_stats.reset_stats()
        self.HUD.update_scores()
        self.HUD.update_level()
        self._reset_level()
        self.ship._center_ship()
        self.game_active = True
        pygame.mouse.set_visible(False)



    def _update_screen(self):
        """Draw the background and the character"""
        self.screen.blit(self.bg, (0,0))
        self.ship.draw()
        self.alien_fleet.draw()
        self.HUD.draw()

        if not self.game_active:
             self.play_button.draw()
             pygame.mouse.set_visible(True)

        pygame.display.flip()

    def _check_events(self):
        """Look for player actions"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                self.game_stats.save_scores()
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN and self.game_active == True:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                 self._check_button_clicked()

    def _check_button_clicked(self):
         """Check if the mouse clicked on the Play button and start the game if it did"""
         mouse_pos = pygame.mouse.get_pos()
         if self.play_button.check_clicked(mouse_pos):
             self.restart_game()

    def _check_keyup_events(self, event):
        """Stops moving the character when the player lets go of the key"""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False            

    def _check_keydown_events(self, event):
        """Starts moving the character or quits the game when the key is pressed down"""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True
        elif event.key == pygame.K_SPACE:
            self.ship.fire() #make sure to add if and : after this line in milestone 3
            self.laser_sound.play()
            self.laser_sound.fadeout(250)

        elif event.key == pygame.K_q:
             self.running = False
             self.game_stats.save_scores()
             pygame.quit()
             sys.exit()
              
                                   
if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()
