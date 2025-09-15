import pygame
from player import Player
from menu import Menu
from scoreboard import ScoreBoard
from results import Results

class TicTacToe:
    """
    A class representing TicTacToe game.
    """
    def __init__(self) -> None:
        """
        Initializes a TicTacToe instance.
        """
        self.BOARD_WIDTH = 600
        self.BOARD_HEIGHT = 700
        self.CELL_SIZE = 200
        self.BLACK = (0,0,0)
        self.YELLOW = (255, 230, 0)
        self.ROWS = self.COLS = 3
        self.SCREEN = pygame.display.set_mode((self.BOARD_WIDTH,self.BOARD_HEIGHT))
        self.PLAYER1 = Player("Player 1", (255,0,0))
        self.PLAYER2 = Player("Player 2", (0,21,255))
        self.SCOREBOARD = ScoreBoard(100, self.PLAYER1, self.PLAYER2)

        # Holds the Rect objects used to represent the gameboard cells.
        self.cells = []
        # Represents the game state.
        self.running = True
        # Represents the player currently making a move.
        self.currentPlayer = self.PLAYER1

        self._setup_cells()
        pygame.display.set_caption("Tic-Tac-Toe")
    
    def _setup_cells(self):
        """
        Creates and stores the empty grid cells.
        """
        for row in range(self.ROWS):
            for col in range(self.COLS):
                x_coord = col * self.CELL_SIZE
                y_coord = row * self.CELL_SIZE + 100
                self.cells.append(pygame.Rect(x_coord, y_coord, self.CELL_SIZE, self.CELL_SIZE))

    def _draw_board(self) -> None:
        """
        Draws the game board and score board.
        """
        self.SCREEN.fill(self.BLACK)
        self.SCOREBOARD.draw(self.SCREEN, self.currentPlayer)
        self._draw_grid_cells()
        self._draw_grid_lines(self.YELLOW)
    
    def _draw_grid_cells(self) -> None:
        """
        Draws the grid cells.
        """
        for cell in self.cells:
            pygame.draw.rect(self.SCREEN, self.BLACK, cell)

    def _draw_grid_lines(self, color: pygame.Color) -> None:
        """
        Draws the grid lines to outline the cells.
        """
        for row in range(1, self.ROWS):
            start_x = 0
            y = self.SCOREBOARD.get_height() + self.CELL_SIZE * row
            end_x = self.BOARD_WIDTH
            pygame.draw.line(self.SCREEN, color, (start_x, y), (end_x, y), 3)
        
        for col in range(1, self.COLS):
            x = self.CELL_SIZE * col
            start_y = self.SCOREBOARD.get_height()
            pygame.draw.line(self.SCREEN, color, (x, start_y), (x, self.BOARD_HEIGHT), 3)

    def _center_coordinate(self, event_coord: tuple[int]) -> tuple[int]:
        """
        Determines the center of the cell containing the provided coordinate.

        Parameters:
            event_coord (tuple(int)): Coordinate contained within the display
        
        Returns:
            (tup(int)): Center of a board cell containing the given coordinate, otherwise (-1,-1).
        """
        for cell in self.cells:
            if cell.collidepoint(event_coord):
                return cell.center
        return (-1, -1)
    
    def _switch_current_player(self) -> None:
        """
        Switches the current player between players 1 and 2 for the game board
        """
        self.currentPlayer = self.PLAYER2 if self.currentPlayer == self.PLAYER1 else self.PLAYER1
            
    def _show_winning_move(self) -> None:
        """
        Outlines the winning move on the game board.
        """
        win_moves = self.currentPlayer.get_win_move()
        for coord in win_moves:
            boarder = pygame.Rect(0,0,self.CELL_SIZE, self.CELL_SIZE)
            boarder.center = coord
            pygame.draw.rect(self.SCREEN, self.currentPlayer.get_color(), boarder, 4)
        pygame.display.flip()
        pygame.time.wait(2500)
    
    def _show_draw(self) -> None:
        """
        Redraws gridlines in white to indicate a draw result.
        """
        self._draw_grid_lines((255,255,255))
        pygame.display.flip()
        pygame.time.wait(2500)
    
    def _cell_available(self, coord: tuple[int]) -> bool:
        """
        Determines if the given coordinate is available for a player to choose.

        Returns:
            bool: True if the cell at the coordinate is empty, otherwise False.
        """
        return not self.PLAYER1.at_coordinate(coord) and not self.PLAYER2.at_coordinate(coord)
    
    def _full_board(self) -> bool:
        """
        Determines if there are any available empty cells.
        
        Returns:
            bool: True is there is a cell available, otherwise False.
        """
        return len(self.cells) == self.PLAYER1.get_move_count() + self.PLAYER2.get_move_count()
    
    def _new_game_(self) -> None:
        """
        Resets the player moves.
        """
        self.PLAYER1.clear_moves()
        self.PLAYER2.clear_moves()
        self._draw_board()

    def _run_menu(self) -> None:
        """
        Runs the menu display until all players select their avatars.
        """
        menu = Menu("Tic-Tac-Toe", self.CELL_SIZE)
        menu.draw(self.SCREEN, self.currentPlayer)
        while self.running and menu.get_display():
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    selection = menu.avatar_selected(event.pos)
                    if (selection != None):
                        self.currentPlayer.set_profile(selection[0], selection[1])
                        self._switch_current_player()
                        menu.update_player_prompt(self.SCREEN, self.currentPlayer)
                        if (self.PLAYER1.has_profile() and self.PLAYER2.has_profile()):
                            menu.set_display(False)
                            self.SCOREBOARD.set_player_avatars()
                            return
            pygame.display.flip()
    
    def _run_game(self) -> None:
        """
        Runs the game loop until it's quit.
        """
        self._draw_board()
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    center_coord = self._center_coordinate(event.pos)
                    if (center_coord != (-1, -1) and self._cell_available(center_coord)):
                        self.currentPlayer.draw(self.SCREEN, center_coord)
                        if (self.currentPlayer.won(self.CELL_SIZE)):
                            self._show_winning_move()
                            Results.draw(self.SCREEN, self.currentPlayer)
                            self._new_game_()
                        elif (self._full_board()):
                            self._show_draw()
                            Results.draw(self.SCREEN, None)
                            self._new_game_()
                        self._switch_current_player()
                        self.SCOREBOARD.draw(self.SCREEN, self.currentPlayer)
                        pygame.display.flip()
                pygame.display.flip()
        pygame.quit()
    
    def run(self) -> None:
        """
        Runs the Tic-Tac-Toe game.
        """
        self._run_menu()
        self._run_game()  