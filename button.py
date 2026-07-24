# """Module to create buttons"""
# import pygame.font 
# from typing import TYPE_CHECKING

# if TYPE_CHECKING:
#     from alien_invasion import AlienInvasion

# class Button:
#     """The class to build buttons on the screen"""
#     def __init__(self, game: 'AlienInvasion', msg):
#         """This Sets up the button's size, shape, and position"""
#         self.game = game
#         self.screen = game.screen
#         self.boundaries = game.screen.get_rect()
#         self.settings = game.settings
#         self.font = pygame.font.Font(self.settings.font_file, 
#             self.settings.button_font_size)
#         self.rect = pygame.Rect(0,0,self.settings.button_w, self.settings.bullet_h)
#         self.rect.center = self.boundaries.center
#         self._prep_msg(msg)

#     def _prep_msg(self, msg):
#         """Turns text into image and centers it inside the buttton"""
#         self.msg_image = self.font.render(msg, True, self.settings.text_color, None) 
#         self.msg_image_rect = self.msg_image.get_rect()
#         self.msg_image_rect.center = self.rect.center   
        
#     def draw(self):
#         """This draws the button background on the screen"""
#         self.screen.fill(self.settings.button_color, self.rect)
#         self.screen.blit(self.msg_image, self.msg_image_rect)   

#     def check_clicked(self, mouse_pos):
#         """Return True if the player clicked inside the button"""
#         return self.rect.collidepoint(mouse_pos)



