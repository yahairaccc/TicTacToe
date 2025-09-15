import pygame
from player import Player
from pathlib import Path
from typing import Optional

class Menu:
    """
    A class representing a game menu and allows a player to select their avatars.
    """
    def __init__(self, game_title: str, size: int) -> None:
        """
        Initializes a Menu instance.

        Parameters:
            game_title (str): Name of the game
            size (int): Width and height of the avatar images
            player (Player): Player currently selecting their avatar
        """
        self.BLACK = (0, 0, 0)
        self.RED = (255, 0, 0)
        self.BLUE = (0, 21, 255)

        self.GAME_TITLE = game_title
        self.SIZE = size

        # The following are used for the visual layout.
        self.BORDER_SHIFT = 20
        self.BORDER_EXTENSION = 35
        
        # Indicates whether the menu is being displayed or not.
        self.display = True
        
        # Stores the avatar Surfaces and their corresponding Rect.
        self.avatars = {}

    def draw(self, screen: pygame.Surface, currentPlayer: Player) -> None:
        """
        Displays the game title, prompt, and player avatars for selection.
        """
        screen.fill(self.BLACK)
        self._draw_game_title(screen)
        self._draw_player_prompt(screen, currentPlayer)
        self._draw_player_avatars(screen)
    
    def update_player_prompt(self, screen: pygame.Surface, currentPlayer: Player) -> None:
        """
        Updates the player prompt indicating who is selecting an avatar.

        Parameters:
            screen (Surface): Game display
            player (Player): Player selecting their avatar
        """
        try:
            x_coord = screen.get_width() // 2 - (self.playerName.get_width() + self.prompt.get_width()) // 2
            y_coord = int(screen.get_height() * 0.26)
            # Covers the name of the previous player selecting their avatar.
            pygame.draw.rect(screen, self.BLACK, (x_coord, y_coord, self.playerName.get_width(), self.playerName.get_height()))
            self.playerName = pygame.font.SysFont(None, 40).render(currentPlayer.get_name() + " ", True, currentPlayer.get_color())
            screen.blit(self.playerName, (x_coord, y_coord))
        except AttributeError as e:
            print("ERROR: Menu must define the player name and prompt surface areas.")
    
    def avatar_selected(self, coord: tuple[int]) -> Optional[tuple[int]]:
        """
        Determines the avatar selected by the current player.

        Parameters:
            coord (tuple(int)): Screen coordinate where the user made their selection

        Returns:
            tuple(Surface, Rect): Surface and Rect of selected avatar, otherwise None.
        """
        for char, rec in self.avatars.items():
            if (rec.collidepoint(coord)):
                # The profile of the current player is set to the avatar they clicked on.
                return (char, rec)
        
        return False
    
    def get_display(self) -> bool:
        """
        Gets the value of the display instance variable.

        Returns:
            bool: True if the menu is being displayed, otherwise False.
        """
        return self.display
    
    def set_display(self, display: bool) -> None:
        """
        Sets the display instance variable to the given value.

        Parameters:
            display (bool): New value being assigned
        """
        self.display = display
    
    def _draw_game_title(self, screen: pygame.Surface) -> None:
        """
        Draws the game title onto the screen.
        """
        gameName = pygame.font.SysFont(None, 120).render(self.GAME_TITLE, True, self.RED)
        x_coord = screen.get_width() // 2 - gameName.get_width() // 2
        y_coord = int(screen.get_height() * 0.1)
        screen.blit(gameName, (x_coord, y_coord))
        pygame.draw.rect(screen, self.BLUE, (x_coord - self.BORDER_SHIFT,
                                             y_coord - self.BORDER_SHIFT, 
                                             gameName.get_width() + self.BORDER_EXTENSION, 
                                             gameName.get_height() + self.BORDER_EXTENSION), 5)
    
    def _draw_player_prompt(self, screen: pygame.Surface, currentPlayer: Player) -> None:
        """
        Draws a prompt indicating which player is selecting their avatar.
        """
        self.playerName = pygame.font.SysFont(None, 40).render(currentPlayer.get_name() + " ", True, currentPlayer.get_color())
        self.prompt = pygame.font.SysFont(None, 40).render("select your fighter.", True, (255,255,255))
        x_coord = screen.get_width() // 2 - (self.playerName.get_width() + self.prompt.get_width()) // 2
        y_coord = int(screen.get_height() * 0.26)
        screen.blit(self.playerName, (x_coord, y_coord))
        screen.blit(self.prompt, (x_coord + self.playerName.get_width(), y_coord))

    def _draw_player_avatars(self, screen: pygame.Surface) -> None:
        """
        Draws the available avatars on the screen.
        """
        # Used for defining the display center of the avatar images.
        index = 0
        # For every image within the graphics directory, a Surface and Rect object are
        # created and added to the self.avatars dictionary.
        for file in [file for file in Path('graphics/.').iterdir() if file.suffix.endswith('.png')]:
            character = pygame.image.load(file)
            character = pygame.transform.scale(character, (self.SIZE, self.SIZE))
            dimen = character.get_rect()
            x_coord = screen.get_width() // 2 - character.get_width() * 0.7 if not index % 2 else screen.get_width() // 2 + character.get_width() * 0.7
            y_coord = screen.get_height() * 0.5 if index < 2 else screen.get_height() * 0.8
            dimen.center = (x_coord, y_coord)
            self.avatars[character] = dimen
            screen.blit(character, dimen)
            index = index + 1