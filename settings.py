"""Module that stores the settings in the game"""
from pathlib import Path
class Settings:
    """A class to store game sizes and some file locations"""

    def __init__(self):
        """Set up the games starting numbers and images"""
        self.name = str = 'Alien Invasion'
        self.screen_w = 1200
        self.screen_h = 800
        self.FPS = 60 
        self.bg_file = Path.cwd() / 'Assets' / 'images' / 'Starbasesnow.png'

        self.ship_file = Path.cwd() / 'Assets' / 'images' / 'ship2(no bg).png'
        self.ship_w = 40
        self.ship_h = 60
        self.ship_speed = 5