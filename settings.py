# ============================================================
# settings.py — Constantes e configurações globais do jogo
# ============================================================
# Centraliza todos os valores configuráveis em um único lugar
# para facilitar ajustes de balanceamento e personalização.
# ============================================================

# --- Dimensões da janela ---
LARGURA_TELA = 800
ALTURA_TELA = 600
FPS = 60
TITULO_JANELA = "Space Shooter — Estilo Atari"

# --- Cores (RGB) ---
COR_FUNDO = (10, 10, 30)           # Azul-escuro espacial
COR_NAVE = (0, 255, 180)           # Verde neon
COR_NAVE_BORDA = (0, 180, 120)     # Verde mais escuro para borda da nave
COR_ASTEROIDE = (200, 80, 60)      # Vermelho alaranjado
COR_ASTEROIDE_BORDA = (240, 120, 90)  # Borda mais clara do asteroide
COR_PROJETIL = (255, 255, 0)       # Amarelo brilhante
COR_PROJETIL_RASTRO = (255, 200, 0)   # Amarelo mais suave para rastro
COR_TEXTO = (255, 255, 255)        # Branco
COR_GAME_OVER = (255, 60, 60)      # Vermelho para texto de game over
COR_ESTRELA = (255, 255, 255)      # Branco para estrelas do fundo

# --- Nave do jogador ---
VELOCIDADE_NAVE = 6                 # Pixels por frame
NAVE_LARGURA = 50                   # Largura da nave em pixels
NAVE_ALTURA = 40                    # Altura da nave em pixels

# --- Projéteis ---
VELOCIDADE_PROJETIL = -8            # Negativo = sobe na tela
PROJETIL_LARGURA = 4                # Largura do projétil
PROJETIL_ALTURA = 12                # Altura do projétil
COOLDOWN_TIRO = 15                  # Frames mínimos entre tiros

# --- Asteroides ---
VELOCIDADE_ASTEROIDE_BASE = 2.0      # Velocidade inicial de queda (pixels por frame)
ASTEROIDE_RAIO_MIN = 15             # Raio mínimo do asteroide
ASTEROIDE_RAIO_MAX = 35             # Raio máximo do asteroide
INTERVALO_ASTEROIDE_BASE = 80       # Intervalo de spawn inicial em frames (mais lento no início)
INTERVALO_ASTEROIDE_MIN = 25        # Intervalo de spawn mínimo em frames (dificuldade máxima)
ASTEROIDE_VERTICES = 8              # Número de vértices do polígono

# --- Pontuação ---
PONTOS_POR_ASTEROIDE = 10           # Pontos ganhos ao destruir um asteroide

# --- Estrelas do fundo ---
QUANTIDADE_ESTRELAS = 80            # Número de estrelas no fundo
ESTRELA_TAMANHO_MAX = 3             # Tamanho máximo das estrelas
