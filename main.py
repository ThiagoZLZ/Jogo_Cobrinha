import pygame
from controles import mover_cobra
from comida import Comida
from game_over import checar_game_over, desenhar_game_over

pygame.init()

LARGURA = 600
ALTURA = 400
PRETO = (0, 0, 0)
VERDE = (0, 255, 0)

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Jogo da Cobrinha")

rodando = True

cobra = [[100, 100], [80, 100], [60, 100]]
tamanho = 20

velocidade = 20

lateral = velocidade
desce = 0

comida = Comida(LARGURA, ALTURA, tamanho, cobra)

clock = pygame.time.Clock()

tempo_movimento = 0

game_over = False

while rodando:

    clock.tick(60)
    tempo_movimento += clock.get_time()

    tela.fill(PRETO)

    comida.desenhar(tela)

    if not game_over:
        game_over = checar_game_over(cobra, LARGURA, ALTURA)

        if tempo_movimento > 120:

            cabeca_x = cobra[0][0] + lateral
            cabeca_y = cobra[0][1] + desce

            nova_cabeca = [cabeca_x, cabeca_y]
            cobra.insert(0, nova_cabeca)

            if cabeca_x == comida.x and cabeca_y == comida.y:
                comida.reposicionar(cobra)
            else:
                cobra.pop()

            tempo_movimento = 0

    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            rodando = False

        lateral, desce = mover_cobra(
            evento, lateral, desce, velocidade
        )

    # desenhar cobra
    for parte in cobra:
        pygame.draw.rect(
            tela,
            VERDE,
            (parte[0], parte[1], tamanho, tamanho)
        )

    if game_over:
        desenhar_game_over(tela, LARGURA, ALTURA)

    pygame.display.update()

pygame.quit()

