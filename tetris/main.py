import pygame, sys
from game import Game # type: ignore

# pygame setup
pygame.init()
dark_blue = (44, 44, 127)

# Initialiser une fenetre pour l'affichage
screen = pygame.display.set_mode((300, 600))
# Titre
pygame.display.set_caption("Tetris")
# Pour le temps
clock = pygame.time.Clock()

# Jeu
game = Game()

# Custom event
GAME_UPDATE = pygame.USEREVENT
# Timer event (2 Ms) / Repeatedly create an event on the event queue
pygame.time.set_timer(GAME_UPDATE, 200)

# Boucle du jeu
while True:
    # Selon l'evenement
    for event in pygame.event.get():
        # On quitte
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                game.move_left()
            if event.key == pygame.K_RIGHT:
                game.move_right()
            if event.key == pygame.K_DOWN:
                game.move_down()
            if event.key == pygame.K_UP:
                game.rotate()
        if event.type == GAME_UPDATE:
            game.move_down()

    # Couleur de fond
    screen.fill(dark_blue)
    game.draw(screen)

    # Mettre à jour des parties de l'écran pour les affichages
    pygame.display.update()

    # Limiter le FPS a 60
    clock.tick(60)