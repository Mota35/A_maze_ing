
from mazegen import MazeGenerator
from app.display import display_compacto
from app.config import lendo_o_config
from app.validator import Validator
import sys
from app.solver import bfs, reconstruct_path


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

    display_compacto(maze.maze)

    pai, dist = bfs(maze.maze, config.ENTRY)

    print(config.ENTRY + config.EXIT)
    caminho = reconstruct_path(pai, dist, config.ENTRY, config.EXIT)
    print(caminho)
            

if __name__ == "__main__":
    main()
