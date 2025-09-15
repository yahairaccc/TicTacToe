import pygame
from player import Player

class ScoreBoard:
    """
    A class representing a score board between two players.
    """
    def __init__(self, height: int, player1: Player, player2: Player) -> None:
        """
        Initializes a ScoreBoard instance.

        Parameters:
            height (int): Height of the score board
            player1 (Player): First player of the game
            player2 (Player): Second player of the game
        """
        self.BOARD_HEIGHT = height
        self.PLAYER1 = player1
        self.PLAYER2 = player2
        self.BLACK = (0,0,0)
        self.PADDING = 5
            
    def draw(self, screen: pygame.Surface, currentPlayer: Player) -> None:
        """
        Draws this score board on the screen.
        """
        pygame.draw.rect(screen, self.BLACK, (0, 0, screen.get_width(), self.BOARD_HEIGHT))
        name1 = pygame.font.SysFont(None, 50).render(self.PLAYER1.get_name() + ": " + str(self.PLAYER1.get_wins()), True, self.PLAYER1.get_color())
        name2 = pygame.font.SysFont(None, 50).render(self.PLAYER2.get_name() + ": " + str(self.PLAYER2.get_wins()), True, self.PLAYER2.get_color())

        try:
            x_coord1 = screen.get_width() // 4 - (name1.get_width() + self.IMAGE1.get_width()) // 2
            y_coord1 = (self.BOARD_HEIGHT - name1.get_height()) // 2

            x_coord2 = screen.get_width() // 2 + screen.get_width() // 4 - (name2.get_width() + self.IMAGE2.get_width())// 2
            y_coord2 = (self.BOARD_HEIGHT - name2.get_height()) // 2

            screen.blit(self.IMAGE1, (x_coord1, y_coord1))
            screen.blit(name1, (x_coord1 + self.IMAGE1.get_width() + 3, y_coord1))
            screen.blit(self.IMAGE2, (x_coord2, y_coord2))
            screen.blit(name2, (x_coord2 + self.IMAGE2.get_width() + 3, y_coord2))
            
            # The following adds a boarder around a players name to indicate their turn.
            if (currentPlayer == self.PLAYER1):
                pygame.draw.rect(screen, currentPlayer.get_color(), (x_coord1 - self.PADDING, 
                                                                        y_coord1 - self.PADDING, 
                                                                        self.IMAGE1.get_width() + name1.get_width() + self.PADDING * 3,
                                                                        self.IMAGE1.get_height() + self.PADDING), 2)
            else:
                pygame.draw.rect(screen, currentPlayer.get_color(), (x_coord2 - self.PADDING, 
                                                                        y_coord2 - self.PADDING, 
                                                                        self.IMAGE2.get_width() + name2.get_width() + self.PADDING * 3,
                                                                        self.IMAGE2.get_height() + self.PADDING), 2)
        except AttributeError as e:
            print("ERROR: Scoreboard must define a current player and Players must have a set avatar.")
    
    def get_height(self) -> int:
        """
        Gets the height of this scoreboard.

        Returns:
            int: The height of the scoreboard.
        """
        return self.BOARD_HEIGHT
    
    def set_player_avatars(self) -> None:
        """
        Sets each player avatar image for display.
        """
        if (self.PLAYER1.has_profile() and self.PLAYER2.has_profile()):
            self.IMAGE1 = self.PLAYER1.get_profile()
            self.IMAGE1 = pygame.transform.scale(self.IMAGE1, (int(self.BOARD_HEIGHT * 0.5), int(self.BOARD_HEIGHT * 0.5)))
            self.IMAGE2 = self.PLAYER2.get_profile()
            self.IMAGE2 = pygame.transform.scale(self.IMAGE2, (int(self.BOARD_HEIGHT * 0.5), int(self.BOARD_HEIGHT * 0.5)))