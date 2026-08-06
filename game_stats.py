"""
Program Name: Survivor vs Monsters (Alien Invasion Project)
Author: Chris Martinez
Purpose: Tracks and saves game data like player score, level, remaining lives, and high scores
Starter Code Info: Course starter repository provided by Professor Gabriel Walters.
Date: August 5, 2026
"""

#from pathlib import Path
import json

"""Module to track scores, levels, and remaining player lives"""
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion
    from arsenal import Arsenal

class GameStats():
    """A class to keep track of game information like score, level, and remaining ships."""

    def __init__(self, game: 'AlienInvasion'):
        """This sets up game stats and set the starting high score to zero"""
        self.game = game
        self.settings = game.settings
        self.max_score = 0
        self.init_saved_scores()
        self.reset_stats()

    def init_saved_scores(self):
        """This loads the saved high score from the file, or create a new score file if it doesn't exist"""
        self.path = self.settings.scores_file 
        if self.path.exists() and self.path.stat.__sizeof__() > 20:
            contents = self.path.read_text()
            scores = json.loads(contents)
            self.hi_score = scores.get('hi_score', 0)
        else:
            self.hi_score = 0
            self.save_scores()
            # save the file 

    def save_scores(self):
        """This saves the current high score to a JSON file so it remembers it for next time"""
        scores = {
            'hi_score': self.hi_score
        }
        contents = json.dumps(scores, indent=4)
        try:
            self.path.write_text(contents)
        except FileNotFoundError as e:
            print(f'File Not Found: {e}')

    def reset_stats(self):
        """This resets the player's lives, score, and level back to their starting numbers"""
        self.ships_left = self.settings.starting_ship_count
        self.score = 0
        self.level = 1

    def update(self, collisions):
        """This updates the current score and check if a new high score was made"""
        #update score
        self._update_score(collisions)
        #update max_score
        self._update_max_score()
        #update hi_score
        self._update_hi_score()

    def _update_max_score(self):
        """This checks if the current score is higher than the best score so far, and update it if true"""
        if self.score > self.max_score:
            self.max_score = self.score
       # print(f'Max: {self.max_score}')

    def _update_hi_score(self):
        """This checks if the current score is higher than the best score so far, and update it if true"""
        if self.score > self.hi_score:
            self.hi_score = self.score
       # print(f'Hi: {self.hi_score}')   
    

    def _update_score(self, collisions):
        """This adds points to the score for every alien hit by a laser"""
        for alien in collisions.values():
            self.score += self.settings.alien_points
       # print(f'Basic: {self.score}')

    def update_level(self):
        """Increase the game level number by one when a alien fleet is destroyed"""
        self.level += 1
        print(self.level)



         
        
         