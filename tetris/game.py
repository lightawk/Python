from grid import Grid
from blocks import * # type: ignore
import random

class Game:
    # Constructeur
    def __init__(self):
        # Grille
        self.grid = Grid()
        # Blocks
        self.blocks = [IBlock(), JBlock(), LBlock(), OBlock(), SBlock(), TBlock(), ZBlock()] # type: ignore
        self.current_block = self.get_random_block()
        self.next_block = self.get_random_block()

    # Retourne un bloc aleatoire de la liste
    def get_random_block(self):
        if len(self.blocks) == 0:
            self.blocks = [IBlock(), JBlock(), LBlock(), OBlock(), SBlock(), TBlock(), ZBlock()] # type: ignore
        block = random.choice(self.blocks)
        self.blocks.remove(block)
        return block
    
    # Deplacer le bloc sur la gauche
    def move_left(self):
        self.current_block.move(0, -1)
        if self.block_inside() == False or self.block_fits() == False:
            self.current_block.move(0, 1)

    # Deplacer le bloc sur la droite
    def move_right(self):
        self.current_block.move(0, 1)
        if self.block_inside() == False or self.block_fits() == False:
            self.current_block.move(0, -1)

    # Deplacer le bloc vers le bas
    def move_down(self):
        self.current_block.move(1, 0)
        if self.block_inside() == False or self.block_fits() == False:
            self.current_block.move(-1, 0)
            self.lock_block()

    def lock_block(self):
        tiles = self.current_block.get_cell_positions()
        for position in tiles:
            self.grid.grid[position.row][position.column] = self.current_block.id
        self.current_block = self.next_block
        self.next_block = self.get_random_block()

    def block_fits(self):
        tiles = self.current_block.get_cell_positions()
        for tile in tiles:
            if self.grid.is_empty(tile.row, tile.column) == False:
                return False
            return True

    # Faire tourner un bloc
    def rotate(self):
        self.current_block.rotate()
        if self.block_inside() == False:
            self.current_block.undo_rotation()

    # Verifier si un bloc est a l'interieur de la grille
    def block_inside(self):
        tiles = self.current_block.get_cell_positions()
        for tile in tiles:
            if self.grid.is_inside(tile.row, tile.column) == False:
                return False
            return True
    
    # Dessiner la grille et le bloc
    def draw(self, screen):
        self.grid.draw(screen)
        self.current_block.draw(screen)