import pygame
import sys

pygame.init()
SURF = pygame.display.set_mode((400,400))
SURF.display.set_caption("my game")

while True:
    SURF.fill((70,70,70))
    for event in pygame.event.get():
        if event == pygame.QUIT:
            pygame.quit()
            sys.exit()

    pygame.display.update()
