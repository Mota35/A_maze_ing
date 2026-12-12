from mazegen import MazeGenerator
from mazegen.exceptions import MazeError


def main() -> None:
    mazen = MazeGenerator(5, 5)

    mazen.generate()
    print(mazen.maze)


if __name__ == "__main__":
    main()
