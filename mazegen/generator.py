from .exceptions import NonAdjacentCellsError, InvalidPositionError, MazeError
from .exceptions import InavalidCreation42
from collections import deque
from .pattern42 import Pattern42
import random

"""
    Vai servir para gerar o labirinto

    o valor 15 representa uma celula com todas as paredes
    fechas. Esta representado em hexadecimal, onde:
    norte = 1, este = 2, sul = 4 e oeste = 8
    no total sao 15, que em hexa e representado po F
"""

WALLS_CLOSED = 15


class MazeGenerator:
    def __init__(self, linhas: int, colunas: int):
        self.linhas = linhas
        self.colunas = colunas
        self.maze = self._create_maze()
        self.visited: list[list[int]] = [
            [0 for _ in range(self.colunas)]
            for _ in range(self.linhas)
        ]

    def _create_maze(self) -> list[list[int]]:
        """
            Cria uma matriz inicial com tudo fechado
            tudo inicialido com 15
        """
        return [
            [WALLS_CLOSED for _ in range(self.colunas)]
            for _ in range(self.linhas)
        ]

    def get_neighbors(self, linha: int, coluna: int) -> list[tuple[int, int]]:
        """
            Econtrar as celulas vizinhas
        """
        ls: list[tuple[int, int]] = []
        # norte
        if linha - 1 >= 0:
            ls.append((linha - 1, coluna))
        # este
        if coluna + 1 <= len(self.maze[0]) - 1:
            ls.append((linha, coluna + 1))
        # sul
        if linha + 1 <= len(self.maze) - 1:
            ls.append((linha + 1, coluna))
        # oeste
        if coluna - 1 >= 0:
            ls.append((linha, coluna - 1))
        return ls

    def remove_wall(self,
                    cell1: tuple[int, int],
                    cell2: tuple[int, int]) -> None:
        """
            Abrir uma passagem entre duas celulas
        """
        linha1, coluna1 = cell1
        linha2, coluna2 = cell2

        if (min(linha1, linha2, coluna1, coluna2) < 0):
            raise MazeError("Nenhuma posição deve ser negativa")

        if (
            (abs(linha1 - linha2) > 1 or abs(coluna1 - coluna2) > 1) or
            (linha1 != linha2 and (coluna1 != coluna2)) or
            (linha1 == linha2 and coluna1 == coluna2)
        ):
            raise NonAdjacentCellsError(cell1, cell2)

        if (
            linha1 >= len(self.maze) or linha2 >= len(self.maze) or
            coluna1 >= len(self.maze[0]) or coluna2 >= len(self.maze[0])
        ):
            raise InvalidPositionError(
                cell1,
                cell2,
                (len(self.maze), len(self.maze[0]))
            )

        n1, n2 = 0, 0
        # Oeste e este
        if (linha1 == linha2):
            if (coluna1 < coluna2):
                n1 = 2
                n2 = 8
            elif (coluna1 > coluna2):
                n1 = 8
                n2 = 2
        else:  # norte e sul
            if (linha1 < linha2):
                n1 = 4
                n2 = 1
            elif (linha1 > linha2):
                n1 = 1
                n2 = 4
        self.maze[linha1][coluna1] &= ~n1
        self.maze[linha2][coluna2] &= ~n2

    def generate(self, seed: int | None = None, perfect: bool = False) -> None:
        """
            Executar o algoritimo de geracao do lab
        """
        rng = random.Random(seed)
        if self.linhas >= 7 and self.colunas >= 9:
            patter42 = Pattern42(
                self.linhas, self.colunas, self.visited
            )
            self.visited = patter42.gerar_42()
        else:
            try:
                raise InavalidCreation42(self.linhas, self.colunas)
            except InavalidCreation42 as e:
                print(e)

        stack: deque[tuple[int, int]] = deque()
        stack.append((0, 0))
        self.visited[0][0] = 1
        i, j = 0, 0

        while stack:
            i, j = stack[-1]
            vizinhos: list[tuple[int, int]] = [
                (ni, nj) for ni, nj in self.get_neighbors(i, j)
                if not self.visited[ni][nj]
            ]

            if vizinhos:
                cell = rng.choice(vizinhos)

                self.remove_wall((i, j), cell)
                self.visited[cell[0]][cell[1]] = 1
                stack.append(cell)

            else:
                stack.pop()

        if perfect is False:
            for i in range(len(self.maze)):
                for j in range(len(self.maze[0])):
                    new_vizinhos: list[tuple[int, int]] = [
                        (ni, nj) for ni, nj in self.get_neighbors(i, j)
                        if self.maze[i][j] != 15 and
                        self.maze[ni][nj] in [7, 11, 13, 14]
                    ]
                    if new_vizinhos:
                        cell = rng.choice(new_vizinhos)

                        self.remove_wall((i, j), cell)

    def get_maze(self) -> list[list[int]]:
        return (self.maze)
