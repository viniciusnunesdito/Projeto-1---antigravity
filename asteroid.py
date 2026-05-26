# ============================================================
# asteroid.py — Classe dos asteroides que descem pela tela
# ============================================================

import pygame
import random
import math
from settings import (
    VELOCIDADE_ASTEROIDE_BASE, ASTEROIDE_RAIO_MIN, ASTEROIDE_RAIO_MAX,
    ASTEROIDE_VERTICES, LARGURA_TELA, ALTURA_TELA,
    COR_ASTEROIDE, COR_ASTEROIDE_BORDA
)


class Asteroide(pygame.sprite.Sprite):
    """Asteroide que surge no topo da tela e desce em velocidade constante.
    
    Cada asteroide tem tamanho aleatório e formato irregular
    (polígono com vértices variados) para dar aspecto rochoso realista.
    """

    def __init__(self, velocidade):
        """Inicializa o asteroide com posição, tamanho, forma e velocidade especificados.
        
        Args:
            velocidade: Velocidade de queda do asteroide.
        """
        super().__init__()

        # Define um raio aleatório dentro dos limites configurados
        self.raio = random.randint(ASTEROIDE_RAIO_MIN, ASTEROIDE_RAIO_MAX)

        # Gera os vértices irregulares do polígono (forma rochosa)
        self.vertices = self._gerar_vertices()

        # Cria a superfície com o dobro do raio para acomodar o polígono
        tamanho = self.raio * 2 + 4  # Margem extra para a borda
        self.image = pygame.Surface((tamanho, tamanho), pygame.SRCALPHA)
        self._desenhar_asteroide(tamanho)

        # Posiciona o asteroide em uma posição X aleatória no topo da tela
        pos_x = random.randint(self.raio, LARGURA_TELA - self.raio)
        self.rect = self.image.get_rect(centerx=pos_x, bottom=0)

        self.velocidade = velocidade

    def _gerar_vertices(self):
        """Gera vértices irregulares para criar o formato rochoso.
        
        Distribui os vértices em ângulos uniformes ao redor do centro,
        mas varia o raio de cada vértice para criar irregularidade.
        
        Returns:
            list: Lista de tuplas (x, y) representando os vértices.
        """
        vertices = []
        centro = self.raio + 2  # Centro da superfície (com margem)

        for i in range(ASTEROIDE_VERTICES):
            # Calcula o ângulo de cada vértice (distribuição uniforme)
            angulo = (2 * math.pi / ASTEROIDE_VERTICES) * i

            # Varia o raio entre 70% e 100% do raio base para irregularidade
            raio_variado = self.raio * random.uniform(0.7, 1.0)

            # Converte coordenadas polares para cartesianas
            x = centro + raio_variado * math.cos(angulo)
            y = centro + raio_variado * math.sin(angulo)
            vertices.append((x, y))

        return vertices

    def _desenhar_asteroide(self, tamanho):
        """Desenha o asteroide como um polígono irregular.
        
        Args:
            tamanho: Tamanho da superfície em pixels.
        """
        # Preenchimento do asteroide
        pygame.draw.polygon(self.image, COR_ASTEROIDE, self.vertices)

        # Borda mais clara para dar profundidade
        pygame.draw.polygon(self.image, COR_ASTEROIDE_BORDA, self.vertices, 2)

    def update(self):
        """Move o asteroide para baixo na tela.
        
        O asteroide é removido se ultrapassar a parte inferior da tela.
        A detecção de game over por saída da tela é tratada na classe Jogo.
        """
        self.rect.y += self.velocidade

    def saiu_da_tela(self):
        """Verifica se o asteroide saiu pela parte inferior da tela.
        
        Returns:
            bool: True se o asteroide ultrapassou o limite inferior.
        """
        return self.rect.top > ALTURA_TELA
