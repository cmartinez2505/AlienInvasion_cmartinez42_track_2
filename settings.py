"""
Program Name: Survivor vs Monsters (Alien Invasion Project Reskined)
Author: Chris Martinez
Purpose: Stores settings, screen dimensions, asset file paths using pathlib, and game speeds.
Starter Code Info: Course starter repository provided by Professor Gabriel Walters.
Date: July 26, 2026
"""


"""Module that stores the settings in the game"""
from pathlib import Path
class Settings:
    """A class to store game sizes and some file locations"""

    def __init__(self):
        """Set up the games starting numbers, images, and speeds"""
        self.name = str = 'Alien Invasion'
        self.window_title = 'Survivor vs Monsters - Track 2'
        self.screen_w = 1200
        self.screen_h = 800
        self.FPS = 60 
        self.bg_file = Path.cwd() / 'Assets' / 'images' / 'background_2.png'
        self.difficulty_scale = 1.1
        self.scores_file = Path.cwd() / 'Assets' / 'file' / 'scores.json'


        self.ship_file = Path.cwd() / 'Assets' / 'images' / 'new_person.png'
        self.ship_w = 40
        self.ship_h = 60

        self.bullet_file = Path.cwd() / 'Assets' / 'images' / 'bullet.png'
        self.laser_sound = Path.cwd() / 'Assets' / 'sound' / 'retro_bullet.mp3'
        self.impact_sound = Path.cwd() / 'Assets' / 'sound' / 'impact.mp3'

        self.alien_file = Path.cwd() / 'Assets' / 'images' / 'monster_1.png'
        self.alien_w = 40
        self.alien_h = 40
        self.fleet_direction = 1

        self.button_w = 200
        self.button_h = 50
        self.button_color = (0,135,50)

        self.text_color = (255,255,255)
        self.button_font_size = 48
        self.HUD_font_size = 20
        self.font_file = Path.cwd() / 'Assets' / 'Fonts' / 'Orbitron' / 'Orbitron-Bold.ttf'

        self.play_button_image_path = Path.cwd() / 'Assets' / 'Images' / 'new_button.png'
        self.button_width = 200
        self.button_height = 200

    def initialize_dynamic_settings(self):
        """This sets up speed and count settings that change or reset as the game goes on"""
        self.ship_speed = 5
        self.starting_ship_count = 3

        self.bullet_w = 25
        self.bullet_h = 80
        self.bullet_speed = 7
        self.bullet_amount = 5

        self.fleet_speed = 2.5
        self.fleet_drop_speed = 40
        self.alien_points = 50


    def increase_difficulty(self):
         """Speeds up the ship, bullets, and aliens to make the game harder as the levels increase."""
         self.ship_speed *= self.difficulty_scale
         self.bullet_speed *= self.difficulty_scale
         self.fleet_speed *= self.difficulty_scale
