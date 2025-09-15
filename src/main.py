import pygame
from tictactoe import TicTacToe

def main():
    pygame.init()
    game = TicTacToe()
    game.run()

if __name__=="__main__":
    main()