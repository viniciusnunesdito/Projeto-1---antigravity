# ============================================================
# main.py — Ponto de entrada do jogo Space Shooter
# ============================================================
# Execute este arquivo para iniciar o jogo:
#   python main.py
# ============================================================

from game import Jogo


def main():
    """Função principal que inicializa e executa o jogo."""
    jogo = Jogo()
    jogo.rodar()


# Garante que o jogo só roda quando executado diretamente
if __name__ == "__main__":
    main()
