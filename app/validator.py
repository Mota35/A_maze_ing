from .exceptions import PositionError


class Validator:
    def __init__(
        self,
        maze: list[list[int]],
        entrada: str,
        saida: str
    ) -> None:
        self.maze = maze
        self.entrada = entrada
        self.saida = saida

    def _ES_dentro_do_limite(self) -> None:
        colunas = len(self.maze[0])
        linhas = len(self.maze)
        Ei, Ej = map(int, self.entrada.split(","))
        Si, Sj = map(int, self.saida.split(","))

        if Ei == Si and Ej == Sj:
            raise PositionError()
        if (
            (Ei < 0 or Ej < 0) or
            (Ei >= linhas or Ej >= colunas)
        ):
            raise PositionError("E")
        if (
            (Si < 0 or Sj < 0) or
            (Si >= linhas or Sj >= colunas)
        ):
            raise PositionError("S")
        if (self.maze[Ei][Ej] == 15):
            raise PositionError("E_42")
        if (self.maze[Si][Sj] == 15):
            raise PositionError("S_42")
