# ============================================================
# bullet.py — Classe dos projéteis disparados pela nave
# ============================================================

import pygame
from settings import (
    VELOCIDADE_PROJETIL, PROJETIL_LARGURA, PROJETIL_ALTURA,
    COR_PROJETIL, COR_PROJETIL_RASTRO
)


class Projetil(pygame.sprite.Sprite):
    """Projétil disparado pela nave do jogador.
    
    Move-se para cima na tela com velocidade constante.
    Remove-se automaticamente ao sair da tela.
    Possui efeito visual de rastro (trail) para dar sensação de velocidade.
    """

    def __init__(self, x, y):
        """Inicializa o projétil na posição fornecida.
        
        Args:
            x: Posição horizontal central do projétil
            y: Posição vertical inicial (topo da nave)
        """
        super().__init__()

        # Cria a superfície do projétil com canal alpha para transparência
        self.image = pygame.Surface(
            (PROJETIL_LARGURA, PROJETIL_ALTURA), pygame.SRCALPHA
        )

        # Desenha o corpo principal do projétil (retângulo amarelo brilhante)
        pygame.draw.rect(
            self.image, COR_PROJETIL,
            (0, 0, PROJETIL_LARGURA, PROJETIL_ALTURA)
        )

        # Desenha o rastro na parte inferior (efeito de cauda)
        rastro_altura = PROJETIL_ALTURA // 2
        for i in range(rastro_altura):
            # Diminui a opacidade gradualmente para criar o efeito de fade
            alpha = 255 - int((i / rastro_altura) * 200)
            cor_rastro = (*COR_PROJETIL_RASTRO, alpha)
            pygame.draw.rect(
                self.image, cor_rastro,
                (0, PROJETIL_ALTURA - rastro_altura + i, PROJETIL_LARGURA, 1)
            )

        # Posiciona o projétil centralizado na posição X fornecida
        self.rect = self.image.get_rect(centerx=x, bottom=y)
        self.velocidade = VELOCIDADE_PROJETIL

    def update(self):
        """Move o projétil para cima e remove se sair da tela."""
        self.rect.y += self.velocidade

        # Remove o sprite se ultrapassar o topo da tela
        if self.rect.bottom < 0:
            self.kill()
