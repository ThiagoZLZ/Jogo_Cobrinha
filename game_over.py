import pygame

def checar_game_over(cobra, largura, altura):
    cabeca = cobra[0]

    if (
        cabeca[0] < 0 or
        cabeca[0] >= largura or
        cabeca[1] < 0 or
        cabeca[1] >= altura
    ):
        return True
    
    if cabeca in cobra[1:]:
        return True
    
    return False

def desenhar_game_over(tela, largura, altura):
    fonte = pygame.font.SysFont("Arial", 50)
    texto = fonte.render("GAME OVER", True, (255, 0, 0))

    rect = texto.get_rect(center=(largura // 2, altura // 2))

    tela.blit(texto, rect)