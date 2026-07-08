import pygame

def mover_cobra(evento, lateral, desce, velocidade):
    if evento.type == pygame.KEYDOWN:

        if evento.key == pygame.K_UP:
            if desce == 0:
                lateral = 0
                desce = -velocidade

        elif evento.key == pygame.K_DOWN:
            if desce == 0:
                lateral = 0
                desce = velocidade

        elif evento.key == pygame.K_LEFT:
            if lateral == 0:
                lateral = -velocidade
                desce = 0

        elif evento.key == pygame.K_RIGHT:
            if lateral == 0:
                lateral = velocidade
                desce = 0

    return lateral, desce       