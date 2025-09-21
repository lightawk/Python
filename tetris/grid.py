import pygame
from colors import Colors # type: ignore

# Grille
class Grid:
    # Constructeur
    def __init__(self):
        self.num_rows = 20
        self.num_cols = 10
        self.cell_size = 30
        self.grid = [[0 for j in range(self.num_cols)] for i in range(self.num_rows)]
        self.colors = Colors.get_cell_colors()

    # Afficher la grille
    def print_grid(self):
        for row in range(self.num_rows):
            for column in range(self.num_cols):
                print(self.grid[row][column], end = " ")
            print()

    # Recuperer les couleurs sous forme de liste
    #def get_cell_colors(self):
    #    dark_grey = (26, 31, 40)
    #    green = (47, 230, 23)
    #    red = (232, 18, 18)
    #    orange = (226, 116, 17)
    #    yellow = (237, 234, 4)
    #    purple = (166, 0, 247)
    #    cyan = (21, 204, 209)
    #    blue = (13, 64, 216)

    #    return [dark_grey, green, red, orange, yellow, purple, cyan, blue]

    def is_inside(self, row, column):
        if row >= 0 and row < self.num_rows and column >=0 and column < self.num_cols:
            return True
        return False
    
    # Verifier si une case est vide
    def is_empty(self, row, column):
        if self.grid[row][column] == 0:
            return True
        return False
    
    # Dessiner la grille
    def draw(self, screen):
        for row in range(self.num_rows):
            for column in range(self.num_cols):
                # Cellule
                cell_value = self.grid[row][column]
                # Objet pour stocker des coordonnees du rectangle a dessiner
                cell_rect = pygame.Rect(column*self.cell_size +1,
                                        row*self.cell_size +1,
                                        self.cell_size -1,
                                        self.cell_size -1
                )
                # Dessiner le rectangle
                pygame.draw.rect(screen,
                                 self.colors[cell_value],
                                 cell_rect
                )

        #self.grid = [
        #    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        #    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        #    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        #    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        #    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        #    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        #    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        #    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        #    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        #    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        #    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        #    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        #    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        #    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        #    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        #    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        #    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        #    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        #    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        #    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
        #]