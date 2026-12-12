# a matriz de 42 tem 5 de altura para 7 de largura
# o meio deve estar livre

class Pattern42:
    def __init__(self, linha: int,
                 coluna: int,
                 mat: list[list[int]]) -> None:
        self.linha = linha
        self.coluna = coluna
        self.mat = mat

    def gerar_42(self) -> list[list[int]]:
        i, j = (self.linha // 2, self.coluna // 2)


        # escrevendo o 4
        self.mat[i][j - 1] = 1
        self.mat[i + 1][j - 1] = 1
        for n in range(1, 4):
            self.mat[i - 1][j - n] = 1
        self.mat[i - 2][j - 3] = 1
        self.mat[i - 3][j - 3] = 1

        # escrevendo o 2
        for n in range(1, 4):
            self.mat[i + 1][j + n] = 1
        for n in range(1, 4):
            self.mat[i - 3][j + n] = 1
        for n in range(1, 4):
            self.mat[i - 1][j + n] = 1
        self.mat[i][j + 1] = 1
        self.mat[i - 2][j + 3] = 1

        return (self.mat)
