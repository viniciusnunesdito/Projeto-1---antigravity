# ============================================================
# game.py — Loop principal e gerenciamento de estado do jogo
# ============================================================
# Este é o coração do jogo. Controla o loop principal, o spawn
# de asteroides, colisões, renderização e transições de estado.
# ============================================================

import pygame
import random
import math
from settings import (
    LARGURA_TELA, ALTURA_TELA, FPS, TITULO_JANELA,
    COR_FUNDO, COR_TEXTO, COR_GAME_OVER, COR_ESTRELA,
    VELOCIDADE_ASTEROIDE_BASE, INTERVALO_ASTEROIDE_BASE,
    INTERVALO_ASTEROIDE_MIN, PONTOS_POR_ASTEROIDE,
    QUANTIDADE_ESTRELAS, ESTRELA_TAMANHO_MAX
)
from player import Nave
from asteroid import Asteroide


class Jogo:
    """Classe principal que gerencia todo o ciclo de vida do jogo.
    
    Responsabilidades:
    - Inicializar Pygame e criar a janela
    - Gerenciar o loop principal (eventos, atualização, renderização)
    - Controlar o spawn de asteroides
    - Detectar colisões
    - Exibir HUD e tela de game over
    """

    def __init__(self):
        """Inicializa o Pygame, a janela e os recursos do jogo."""
        pygame.init()

        # Cria a janela do jogo
        self.tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
        pygame.display.set_caption(TITULO_JANELA)

        # Relógio para controlar o FPS
        self.relogio = pygame.time.Clock()

        # Fonte para o HUD e textos (monoespaçada para estilo retrô)
        self.fonte_hud = pygame.font.SysFont("consolas", 24)
        self.fonte_titulo = pygame.font.SysFont("consolas", 48, bold=True)
        self.fonte_subtitulo = pygame.font.SysFont("consolas", 20)

        # Gera as estrelas do fundo (posição e tamanho fixos, brilho variável)
        self.estrelas = self._gerar_estrelas()

        # Inicializa o estado do jogo
        self._resetar_jogo()

    def _gerar_estrelas(self):
        """Gera posições e tamanhos aleatórios para as estrelas do fundo.
        
        Returns:
            list: Lista de tuplas (x, y, tamanho, velocidade_brilho)
                  para cada estrela.
        """
        estrelas = []
        for _ in range(QUANTIDADE_ESTRELAS):
            x = random.randint(0, LARGURA_TELA)
            y = random.randint(0, ALTURA_TELA)
            tamanho = random.randint(1, ESTRELA_TAMANHO_MAX)
            # Fase aleatória para o efeito de piscar (cada estrela pisca independente)
            fase = random.uniform(0, 2 * math.pi)
            estrelas.append((x, y, tamanho, fase))
        return estrelas

    def _resetar_jogo(self):
        """Reinicia todos os elementos do jogo para o estado inicial."""
        # Grupos de sprites para gerenciamento coletivo
        self.todos_sprites = pygame.sprite.Group()
        self.grupo_projeteis = pygame.sprite.Group()
        self.grupo_asteroides = pygame.sprite.Group()

        # Cria a nave do jogador e a adiciona ao grupo geral
        self.nave = Nave()
        self.todos_sprites.add(self.nave)

        # Estado do jogo
        self.pontuacao = 0
        self.contador_spawn = 0   # Conta frames para spawnar asteroides
        self.game_over = False
        self.frame_count = 0      # Contador global de frames para animações

    def _spawnar_asteroide(self):
        """Cria um novo asteroide e o adiciona aos grupos de sprites.
        
        A velocidade aumenta de forma gradual com base na pontuação.
        """
        # A velocidade inicial sobe 0.1 a cada 10 pontos (ex: 100 pontos -> +1.0 na velocidade)
        velocidade_atual = VELOCIDADE_ASTEROIDE_BASE + (self.pontuacao * 0.01)
        
        # Limita a velocidade para manter o jogo desafiador, mas possível (máx: 7.5)
        velocidade_atual = min(velocidade_atual, 7.5)
        
        asteroide = Asteroide(velocidade_atual)
        self.grupo_asteroides.add(asteroide)
        self.todos_sprites.add(asteroide)

    def _processar_eventos(self):
        """Processa todos os eventos do Pygame (teclado, fechar janela).
        
        Returns:
            bool: False se o jogo deve encerrar, True caso contrário.
        """
        for evento in pygame.event.get():
            # Evento de fechar a janela
            if evento.type == pygame.QUIT:
                return False

            # Eventos de teclas pressionadas
            if evento.type == pygame.KEYDOWN:
                if self.game_over:
                    # Na tela de game over: R reinicia, Esc sai
                    if evento.key == pygame.K_r:
                        self._resetar_jogo()
                    elif evento.key == pygame.K_ESCAPE:
                        return False
                else:
                    # Durante o jogo: Espaço atira
                    if evento.key == pygame.K_SPACE:
                        projetil = self.nave.atirar()
                        if projetil:
                            self.grupo_projeteis.add(projetil)
                            self.todos_sprites.add(projetil)

        return True

    def _atualizar(self):
        """Atualiza a lógica do jogo: sprites, spawn e colisões."""
        if self.game_over:
            return

        # Atualiza todos os sprites (posição, animação, etc.)
        self.todos_sprites.update()

        # Controla o spawn periódico de asteroides com taxa adaptativa
        self.contador_spawn += 1
        
        # O intervalo de spawn diminui à medida que os pontos aumentam
        # A cada 10 pontos, o tempo de spawn diminui em 1 frame, até o limite mínimo configurado
        intervalo_atual = max(
            INTERVALO_ASTEROIDE_MIN,
            INTERVALO_ASTEROIDE_BASE - int(self.pontuacao * 0.1)
        )
        
        if self.contador_spawn >= intervalo_atual:
            self.contador_spawn = 0
            self._spawnar_asteroide()

        # --- Detecção de colisões ---

        # Projétil acerta asteroide: ambos são destruídos, pontuação aumenta
        colisoes = pygame.sprite.groupcollide(
            self.grupo_projeteis, self.grupo_asteroides, True, True
        )
        for projeteis_colididos in colisoes.values():
            self.pontuacao += PONTOS_POR_ASTEROIDE * len(projeteis_colididos)

        # Asteroide colide com a nave: game over
        if pygame.sprite.spritecollide(self.nave, self.grupo_asteroides, False):
            self.game_over = True

        # Asteroide sai pela parte inferior da tela: game over
        for asteroide in self.grupo_asteroides:
            if asteroide.saiu_da_tela():
                self.game_over = True
                break

    def _desenhar_fundo(self):
        """Desenha o fundo espacial com estrelas que piscam sutilmente."""
        self.tela.fill(COR_FUNDO)

        # Desenha cada estrela com brilho variável baseado no frame atual
        for x, y, tamanho, fase in self.estrelas:
            # Calcula o brilho usando uma onda senoidal para efeito de piscar
            brilho = 0.5 + 0.5 * math.sin(self.frame_count * 0.03 + fase)
            intensidade = int(100 + 155 * brilho)
            cor = (intensidade, intensidade, intensidade)

            pygame.draw.circle(self.tela, cor, (x, y), tamanho)

    def _desenhar_hud(self):
        """Desenha o HUD com a pontuação atual no canto superior esquerdo."""
        texto = self.fonte_hud.render(
            f"PONTOS: {self.pontuacao}", True, COR_TEXTO
        )
        self.tela.blit(texto, (15, 15))

    def _desenhar_game_over(self):
        """Desenha a tela de game over com efeito de pulso no texto.
        
        O texto principal pulsa (varia de tamanho/opacidade) usando
        uma função senoidal baseada no contador de frames.
        """
        # Escurece a tela com uma camada semi-transparente
        overlay = pygame.Surface((LARGURA_TELA, ALTURA_TELA), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        self.tela.blit(overlay, (0, 0))

        # Calcula o efeito de pulso (escala suave entre 0.8 e 1.0)
        pulso = 0.9 + 0.1 * math.sin(self.frame_count * 0.05)

        # Título "GAME OVER" com efeito de pulso via variação de cor
        intensidade_r = int(255 * pulso)
        cor_pulso = (intensidade_r, 60, 60)
        texto_game_over = self.fonte_titulo.render("GAME OVER", True, cor_pulso)
        rect_go = texto_game_over.get_rect(
            center=(LARGURA_TELA // 2, ALTURA_TELA // 2 - 40)
        )
        self.tela.blit(texto_game_over, rect_go)

        # Pontuação final
        texto_pontos = self.fonte_hud.render(
            f"Pontuação Final: {self.pontuacao}", True, COR_TEXTO
        )
        rect_pts = texto_pontos.get_rect(
            center=(LARGURA_TELA // 2, ALTURA_TELA // 2 + 20)
        )
        self.tela.blit(texto_pontos, rect_pts)

        # Instruções para reiniciar ou sair
        texto_reiniciar = self.fonte_subtitulo.render(
            "[R] Reiniciar    [ESC] Sair", True, COR_TEXTO
        )
        rect_re = texto_reiniciar.get_rect(
            center=(LARGURA_TELA // 2, ALTURA_TELA // 2 + 70)
        )
        self.tela.blit(texto_reiniciar, rect_re)

    def _renderizar(self):
        """Renderiza todos os elementos visuais na tela."""
        # Desenha o fundo estrelado
        self._desenhar_fundo()

        # Desenha todos os sprites (nave, projéteis, asteroides)
        self.todos_sprites.draw(self.tela)

        # Desenha o HUD com a pontuação
        self._desenhar_hud()

        # Desenha a tela de game over se o jogo acabou
        if self.game_over:
            self._desenhar_game_over()

        # Atualiza a tela (double buffering)
        pygame.display.flip()

    def rodar(self):
        """Executa o loop principal do jogo.
        
        O loop roda até que o jogador feche a janela ou pressione ESC
        na tela de game over. Mantém o FPS configurado constante.
        """
        rodando = True

        while rodando:
            # Controla o FPS
            self.relogio.tick(FPS)
            self.frame_count += 1

            # Processa eventos (retorna False se deve encerrar)
            rodando = self._processar_eventos()

            # Atualiza a lógica do jogo
            self._atualizar()

            # Renderiza todos os elementos na tela
            self._renderizar()

        # Encerra o Pygame ao sair do loop
        pygame.quit()
