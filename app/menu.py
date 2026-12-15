from .display import display_blocos, obter_tema
from mazegen import MazeGenerator
from .config import Config


# Temas: classico, escuro, azul, verde, colorido
TEMA = ["classico", "escuro", "azul", "verde", "colorido"]

def menu(
        maze: list[list[int]],
        entry: tuple[int, int],
        exit_: tuple[int, int],
        config: Config) -> None:
    """Exibe o menu de opções para o usuário."""
    collor = 0
    while True:
        display_blocos(
                maze.maze,
                (entry[1], entry[0]),
                (exit_[1], exit_[0]),
                obter_tema(TEMA[collor]),
            )
        print()
        print("=== A-Maze-ing ===")
        print("1. Re-generate a new maze")
        print("2. Show / Hide the shortest path")
        print("3. Rotate the wall colours")
        print("4. Quit")
        choice = input("Choice (1-4): ")

        if choice == "1":
            maze = MazeGenerator(config.HEIGHT, config.WIDTH)
            maze.generate(config.SEED, config.PERFECT)
        elif choice == "2":
            print("Ainda nao foi implementada")
        elif choice == "3":
            collor += 1
            if collor == 5:
                collor = 0
        elif choice == "4":
            print("Saindo do programa.")
            break
        else:
            print("Opção inválida. Tente novamente.")
