import pygame
import random

class Comida:
    def __init__(self, largura, altura, tamanho, cobra):
        self.largura = largura
        self.altura = altura
        self.tamanho = tamanho
        self.cor = (0, 255, 0)

        self.reposicionar(cobra)

    def reposicionar(self, cobra):
        while True:
            self.x = random.randrange(0, self.largura, self.tamanho)
            self.y = random.randrange(0, self.altura, self.tamanho)

            if [self.x, self.y] not in cobra:
                break

    def desenhar(self, tela):
        raio = self.tamanho // 2

        pygame.draw.circle(
            tela,
            self.cor,
            (self.x + raio, self.y + raio),
            raio
        )