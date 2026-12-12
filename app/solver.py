
from collections import deque


def bfs(
    maze: list[list[int]], entry: str
) -> tuple[list[list[tuple[int, int] | None]], list[list[int]]]:

    linhas = len(maze)
    colunas = len(maze[0])

    fila: deque[tuple[int, int]] = deque()

    dist: list[list[int]] = [
        [-1 for _ in range(colunas)]
        for _ in range(linhas)
    ]

    pai: list[list[tuple[int, int] | None]] = [
        [None for _ in range(colunas)]
        for _ in range(linhas)
    ]

    Oi, Oj = map(int, entry.split(","))

    dist[Oi][Oj] = 0
    pai[Oi][Oj] = (Oi, Oj)
    fila.append((Oi, Oj))

    # Norte, Este, Sul, Oeste
    direcoes = [
        (-1, 0, 1),
        (0, 1, 2),
        (1, 0, 4),
        (0, -1, 8)
    ]

    while fila:
        i, j = fila.popleft()

        for di, dj, parede in direcoes:
            ni = i + di
            nj = j + dj

            if not (0 <= ni < linhas and 0 <= nj < colunas):
                continue

            # Verificar se a parede está fechada
            if maze[i][j] & parede:
                continue

            # Verificar se já foi visitado
            if dist[ni][nj] != -1:
                continue

            dist[ni][nj] = dist[i][j] + 1
            pai[ni][nj] = (i, j)

            fila.append((ni, nj))

    return pai, dist


def reconstruct_path(
    pai: list[list[tuple[int, int] | None]],
    dist: list[list[int]],
    entry: str,
    exit: str
) -> list[tuple[int, int]] | None:

    Oi, Oj = map(int, entry.split(","))
    Ei, Ej = map(int, exit.split(","))

    # Verificar se existe caminho
    if dist[Ei][Ej] == -1:
        return None

    caminho: list[tuple[int, int]] = []

    atual: tuple[int, int] | None = (Ei, Ej)

    while atual != (Oi, Oj):
        if atual is None:
            return None

        caminho.append(atual)

        i, j = atual
        atual = pai[i][j]

        if atual is None:
            return None

    caminho.append((Oi, Oj))

    # Inverter para ficar da entrada até à saída
    caminho.reverse()

    return caminho


def get_directions(
    caminho: list[tuple[int, int]]
) -> list[str]:

    movimentos = []

    for i in range(len(caminho) - 1):
        linha1, coluna1 = caminho[i]
        linha2, coluna2 = caminho[i + 1]

        if linha2 < linha1:
            movimentos.append("N")
        elif coluna2 > coluna1:
            movimentos.append("E")
        elif linha2 > linha1:
            movimentos.append("S")
        elif coluna2 < coluna1:
            movimentos.append("W")

    return movimentos
