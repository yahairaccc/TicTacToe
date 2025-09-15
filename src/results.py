import pygame
from player import Player
from typing import Optional

class Results:
    """
    A class to represent game results.
    """
    WHITE = (255,255,255)
    YELLOW = (255, 230, 0)

    # The following are used for positioning text into the screen.
    BORDER_SHIFT = 20
    BORDER_EXTENSION = 35

    @staticmethod
    def draw(screen: pygame.Surface, player: Optional[Player]):
        """
        Draws the provided player as the game winner, if none than the game was a draw.

        Parameters:
            screen (Surface): Game display
            player (Player): Game winner
        """
        screen.fill((0,0,0))
        
        if (player != None):
            winner = pygame.font.SysFont(None, 80).render(player.get_name().upper() + " WINS", True, player.get_color())
        else:
            winner = pygame.font.SysFont(None, 80).render("DRAW", True, Results.WHITE)
        
        x_coord = screen.get_width() // 2 - winner.get_width() // 2
        y_coord = screen.get_height() // 2 - winner.get_height() // 2
        
        screen.blit(winner, (x_coord, y_coord))
        
        # The following adds a border around the game result text.
        pygame.draw.rect(screen, Results.YELLOW, (x_coord - Results.BORDER_SHIFT, 
                                                  y_coord - Results.BORDER_SHIFT, 
                                                  winner.get_width() + Results.BORDER_EXTENSION, 
                                                  winner.get_height() + Results.BORDER_EXTENSION), 5)
        pygame.display.flip()
        pygame.time.wait(3000)