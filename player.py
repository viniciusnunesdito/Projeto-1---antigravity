# ============================================================
# player.py — Classe da nave controlada pelo jogador
# ============================================================

import pygame
from settings import (
    VELOCIDADE_NAVE, NAVE_LARGURA, NAVE_ALTURA,
    LARGURA_TELA, ALTURA_TELA,
    COR_NAVE, COR_NAVE_BORDA, COOLDOWN_TIRO
)
from bullet import Projetil


class Nave(pygame.sprite.Sprite):
    """Nave espacial controlada pelo jogador.
    
    Move-se horizontalmente com as setas do teclado.
    Dispara projéteis com a barra de espaço.
    Desenhada como um triângulo verde neon no estilo Atari.
    """

    def __init__(self):
        """Inicializa a nave na parte inferior central da tela."""
        super().__init__()

        # Cria a superfície da nave com canal alpha para transparência
        self.image = pygame.Surface(
            (NAVE_LARGURA, NAVE_ALTURA), pygame.SRCALPHA
        )
        self._desenhar_nave()

        # Posiciona a nave no centro-inferior da tela
        self.rect = self.image.get_rect(
            centerx=LARGURA_TELA // 2,
            bottom=ALTURA_TELA - 20
        )

        # Controle de cooldown para evitar tiros em rajada infinita
        self.cooldown_tiro = 0

    def _desenhar_nave(self):
        """Desenha o visual da nave como um triângulo estilizado.
        
        O triângulo aponta para cima, com borda mais escura
        para dar profundidade ao estilo retrô.
        """
        # Define os vértices do triângulo (ponta no topo, base embaixo)
        pontos = [
            (NAVE_LARGURA // 2, 0),          # Ponta superior (centro)
            (0, NAVE_ALTURA),                  # Canto inferior esquerdo
            (NAVE_LARGURA, NAVE_ALTURA)        # Canto inferior direito
        ]

        # Desenha o preenchimento da nave
        pygame.draw.polygon(self.image, COR_NAVE, pontos)

        # Desenha a borda para dar profundidade visual
        pygame.draw.polygon(self.image, COR_NAVE_BORDA, pontos, 2)

        # Adiciona detalhe central (linha de cockpit)
        pygame.draw.line(
            self.image, COR_NAVE_BORDA,
            (NAVE_LARGURA // 2, 8),
            (NAVE_LARGURA // 2, NAVE_ALTURA - 5),
            2
        )

    def update(self):
        """Atualiza a posição da nave com base nas teclas pressionadas.
        
        Lê o estado das teclas e move a nave para esquerda ou direita,
        garantindo que ela não saia dos limites da tela.
        """
        # Obtém o estado atual de todas as teclas
        teclas = pygame.key.get_pressed()

        # Movimento para a esquerda
        if teclas[pygame.K_LEFT]:
            self.rect.x -= VELOCIDADE_NAVE

        # Movimento para a direita
        if teclas[pygame.K_RIGHT]:
            self.rect.x += VELOCIDADE_NAVE

        # Limita a nave às bordas da tela
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > LARGURA_TELA:
            self.rect.right = LARGURA_TELA

        # Atualiza o cooldown do tiro
        if self.cooldown_tiro > 0:
            self.cooldown_tiro -= 1

    def atirar(self):
        """Cria e retorna um novo projétil, se o cooldown permitir.
        
        Returns:
            Projetil: Novo projétil posicionado no topo da nave,
                      ou None se o cooldown ainda estiver ativo.
        """
        if self.cooldown_tiro == 0:
            self.cooldown_tiro = COOLDOWN_TIRO
            # Cria o projétil na ponta (centro-superior) da nave
            return Projetil(self.rect.centerx, self.rect.top)
        return None
