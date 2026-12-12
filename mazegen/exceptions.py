class MazeError(Exception):
    def __init__(self, message: str = "Error ao gerar o Labirinto") -> None:
        super().__init__(message)


# verifica se as celulas sao vizinhas
class NonAdjacentCellsError(MazeError):
    def __init__(
            self,
            cell1: tuple[int, int],
            cell2: tuple[int, int],
            message: str | None = None) -> None:
        if message is None:
            super().__init__(
                f"As celulas {cell1} e {cell2} nao sao visinhas"
            )
        else:
            super().__init__(
                f"Maze Error: {message}"
            )


class InvalidDimensionsError(MazeError):
    """Dimensões inválidas do labirinto."""


class InvalidPositionError(MazeError):
    """Posição inválida no labirinto."""
    def __init__(
            self,
            cell1: tuple[int, int],
            cell2: tuple[int, int],
            mat: tuple[int, int],
            message: str | None = None) -> None:
        if message is None:
            super().__init__(
                f"As celulas {cell1} e {cell2} estao fora "
                f"dos limites do labirinto {mat}"
            )
        else:
            super().__init__(
                f"Maze Error: {message}"
            )


class InvalidConfigError(MazeError):
    """Configuração inválida."""


class InavalidCreation42(MazeError):
    def __init__(self, linhas: int, colunas: int):
        super().__init__(
            f"{"="*53}\n"
            f"   Ops! Não dá para desenhar o padrão 42 aqui.   \n"
            f"   O tamanho de linhas e colunas é pequeno demais.   \n"
            f"   Tamanho mínimo necessário: (7, 9)   "
            f"\n{"="*53}"
        )
