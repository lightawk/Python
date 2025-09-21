from colors import Colors # type: ignore
from position import Position # type: ignore
import pygame

class Block:
    # Constructeur
    def __init__(self, id):
        self.id = id
        self.cells = {}
        self.cell_size = 30
        self.row_offset = 0
        self.column_offset = 0
        self.rotation_state = 0
        self.colors = Colors.get_cell_colors()

    # Deplacer le bloc
    def move(self, rows, columns):
        self.row_offset += rows
        self.column_offset += columns

    # Renvoie la position de chaque offset du bloc
    def get_cell_positions(self):
        tiles = self.cells[self.rotation_state]
        moved_tiles = []
        for position in tiles:
            position = Position(position.row + self.row_offset,
                                position.column + self.column_offset
                                )
            moved_tiles.append(position)
        return moved_tiles
    
    # Faire tourner le block
    def rotate(self):
        self.rotation_state += 1
        if self.rotation_state == len(self.cells):
            self.rotation_state = 0

    def undo_rotation(self):
        self.rotation_state -= 1
        if self.rotation_state == 0:
            self.rotation_state = len(self.cells) - 1

    # Dessiner le block
    def draw(self, screen):
        #tiles = self.cells[self.rotation_state]
        tiles = self.get_cell_positions()
        for tile in tiles:
            tile_rect = pygame.Rect(tile.column * self.cell_size + 1, tile.row * self.cell_size + 1,
                                    self.cell_size - 1, self.cell_size - 1)
            pygame.draw.rect(screen, self.colors[self.id], tile_rect)