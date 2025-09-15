from pygame import Rect, Surface, Color

class Player:
    """
    A class representing a player within a game.
    """
    def __init__(self, name: str, color: Color) -> None:
        """
        Initializes a Player instance.

        Parameters:
            name (str): Name of the player
            color (Color): Color to represent the player
        """
        self.name = name
        self.color = color
        self.wins = 0

        # Contains the player's coordinates on the board.
        self.coords = []
        # Contains the player's winning move.
        self.win_move = []
    
    def draw(self, screen: Surface, coord: tuple[int]) -> None:
        """
        Draws this player at the given coordinate and saves their new position.

        Parameters:
            screen (Surface): Game display
            coord (tuple(int)): Coordinate where this player will be drawn
        """
        try:
            self.dimension.center = coord
            screen.blit(self.profile, self.dimension)
            self.coords.append(coord)
        except AttributeError as e:
            print("ERROR: Player requires an avatar to draw.")
    
    def won(self, cell_size: int) -> bool:
        """
        Determines if this player has won and adjusts their win count accordingly.

        Parameters:
            cell_size (int): Used to transform coordinates and identify winning moves

        Returns:
            bool: True if this player has made a winning move, otherwise False. 
        """
        # Represents if the player won the game or not.
        win = False
        
        # Iterates through the player's moves from newest to oldest.
        for idx in range(len(self.coords) - 1, -1, -1):
            coord = self.coords[idx]
            # Identifies a vertical win.
            if ((coord[0], coord[1] - cell_size) in self.coords and (coord[0], coord[1] + cell_size) in self.coords):
                self.win_move.append(coord)
                self.win_move.append((coord[0], coord[1] - cell_size))
                self.win_move.append((coord[0], coord[1] + cell_size))
                win = True
            # Identifies a horizontal win.
            elif ((coord[0] - cell_size,coord[1]) in self.coords and (coord[0] + cell_size, coord[1]) in self.coords):
                self.win_move.append(coord)
                self.win_move.append((coord[0] - cell_size, coord[1]))
                self.win_move.append((coord[0] + cell_size, coord[1]))
                win = True
            # Identifies a bottom-left to top-right diagonal win.
            elif ((coord[0] - cell_size, coord[1] - cell_size) in self.coords and (coord[0] + cell_size, coord[1] + cell_size) in self.coords):
                self.win_move.append(coord)
                self.win_move.append((coord[0] - cell_size, coord[1] - cell_size))
                self.win_move.append((coord[0] + cell_size, coord[1] + cell_size))
                win = True
            # Identifies a top-left to bottom-right diagonal win.
            elif ((coord[0] + cell_size, coord[1] - cell_size) in self.coords and (coord[0] - cell_size, coord[1] + cell_size) in self.coords):
                self.win_move.append(coord)
                self.win_move.append((coord[0] + cell_size, coord[1] - cell_size))
                self.win_move.append((coord[0] - cell_size, coord[1] + cell_size))
                win = True
        
        if (win):
            self.wins += 1

        return win
    
    def at_coordinate(self, new_coord: tuple[int]) -> bool:
        """
        Determines if this player holds a position at the given coordinate.

        Return:
            bools: True if this player holds a position at the given coordinate, otherwise False.
        """
        for coord in self.coords:
            if (coord == new_coord):
                return True
        return False
    
    def clear_moves(self) -> None:
        """
        Clears this player's coordinates and winning move.
        """
        self.coords.clear()
        self.win_move.clear()
    
    def has_profile(self) -> bool:
        """
        Determines if this player has a defined avatar.

        Returns:
            bool: True if this player has a defined profile attribute, otherwise False.
        """
        return hasattr(self, 'profile')

    def get_name(self) -> str:
        """
        Gets this player's name.

        Returns:
            str: This player's name.
        """
        return self.name
    
    def get_color(self) -> Color:
        """
        Gets the color representing this player.
        
        Returns:
            Color: This player's color.
        """
        return self.color
    
    def get_profile(self) -> Surface:
        """
        Gets the avatar representing this player.
        
        Returns:
            Surface: This player's avatar if defined, otherwise None.
        """
        if (self.has_profile()):
            return self.profile
        return None
    
    def get_move_count(self) -> int:
        """
        Gets the number of moves this player has made.
        
        Returns:
            int: This player's number of moves.
        """
        return len(self.coords)
    
    def get_wins(self) -> int:
        """
        Gets this player's number of wins.
        
        Returns:
            int: This player's wins.
        """
        return self.wins
    
    def get_win_move(self) -> list[int]:
        """"
        Retrieves this player's winning move.
        
        Returns:
        list[int]: List of coordinates corresponding to this player's winning move.
        """
        return self.win_move
    
    def set_profile(self, profile: Surface, dimension: Rect) -> None:
        """
        Sets this player's avatar.

        Parameters:
            profile (Surface): Image representing this player
            dimension (Rect): Rectangle outlining this player's image
        """
        self.profile = profile
        self.dimension = dimension  
