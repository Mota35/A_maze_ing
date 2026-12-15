from mazegen import MazeGenerator
from app.display import display_blocos, obter_tema
from app.config import lendo_o_config
from app.validator import Validator
import sys
from app.solver import bfs, reconstruct_path

# Temas: classico, escuro, azul, verde, colorido
TEMA = "classico"


def para_coordenadas(valor) -> tuple[int, int]:
    """Converte ENTRY/EXIT para (x, y) com inteiros.

    Aceita uma string "x,y" ou um tuplo/lista com números ou texto.
    """
    if isinstance(valor, str):
        partes = valor.replace("(", "").replace(")", "").split(",")
    else:
        partes = list(valor)
    return int(partes[0]), int(partes[1])


def main() -> None:
    if len(sys.argv) != 2:
        print(
            f"{"="*53}\n"
            f"    Ops! Nao foi encontrado nenhum ficheiro aqui.\n"
            f"    A entrada deve ser a seguinte:\n"
            f"    > python3 a_maze_ing.py config.txt\n"
            f"{"="*53}"
        )
        sys.exit(1)

    try:
        config = lendo_o_config(sys.argv[1])

    except Exception as e:
        print(f"Erro na configuração: {e}")
        sys.exit(1)

    maze = MazeGenerator(config.HEIGHT, config.WIDTH)
    maze.generate(config.SEED, config.PERFECT)
    try:
        validat = Validator(maze.maze, config.ENTRY, config.EXIT)
        validat._ES_dentro_do_limite()
    except Exception as e:
        print(e)
        sys.exit(1)

    # (x, y) = (coluna, linha), como inteiros, só para o desenho
    entry = para_coordenadas(config.ENTRY)
    exit_ = para_coordenadas(config.EXIT)

    # display_blocos espera (linha, coluna), por isso inverte-se a ordem
    display_blocos(
        maze.maze,
        (entry[1], entry[0]),
        (exit_[1], exit_[0]),
        obter_tema(TEMA),
    )

    # O solver continua a receber os valores originais do config
    pai, dist = bfs(maze.maze, config.ENTRY)
    caminho = reconstruct_path(pai, dist, config.ENTRY, config.EXIT)
    print(f"Caminho: {caminho}")


if __name__ == "__main__":
    main()
