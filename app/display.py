import shutil
import time


PAREDE, LIVRE, PADRAO_42, ENTRADA, SAIDA = range(5)

RESET = "\033[0m"
NEGRITO = "\033[1m"
CIANO = "\033[1;36m"
APAGADO = "\033[2m"

CORES = {
    PAREDE: "\033[48;5;252m",     # cinzento claro
    LIVRE: "",                    # sem cor (fundo do terminal)
    PADRAO_42: "\033[48;5;244m",  # cinzento escuro
    ENTRADA: "\033[48;5;170m",    # magenta/rosa
    SAIDA: "\033[48;5;196m",      # vermelho
}


def _item_legenda(tipo: int, texto: str) -> tuple[str, int]:
    """Devolve (texto colorido, comprimento visível) de um item da legenda."""
    colorido = CORES[tipo] + "  " + RESET + " " + texto
    return colorido, 2 + 1 + len(texto)


def _centrar(texto: str, comprimento: int, largura_terminal: int) -> str:
    margem = max(0, (largura_terminal - comprimento) // 2)
    return " " * margem + texto


def display_blocos(
    mat: list[list[int]],
    entrada: tuple[int, int] | None = None,
    saida: tuple[int, int] | None = None,
) -> None:
    """Desenha o labirinto como blocos coloridos, centrado no terminal.

    Bits das paredes: Norte=1, Este=2, Sul=4, Oeste=8.
    entrada e saida são (linha, coluna) em coordenadas de célula.
    """
    linhas = len(mat)
    colunas = len(mat[0])

    # 1. Grelha grande, toda parede
    grelha = [[PAREDE] * (2 * colunas + 1) for _ in range(2 * linhas + 1)]

    # 2. Abrir células e passagens
    for r, linha in enumerate(mat):
        for c, celula in enumerate(linha):
            gr, gc = 2 * r + 1, 2 * c + 1

            if celula == 15:
                grelha[gr][gc] = PADRAO_42
                continue

            grelha[gr][gc] = LIVRE
            if not celula & 1:  # Norte aberto
                grelha[gr - 1][gc] = LIVRE
            if not celula & 2:  # Este aberto
                grelha[gr][gc + 1] = LIVRE
            if not celula & 4:  # Sul aberto
                grelha[gr + 1][gc] = LIVRE
            if not celula & 8:  # Oeste aberto
                grelha[gr][gc - 1] = LIVRE

    # 2b. Ligar as células do "42" entre si, para os números ficarem
    # sólidos e legíveis (em vez de um xadrez)
    for r in range(linhas):
        for c in range(colunas):
            if mat[r][c] != 15:
                continue
            gr, gc = 2 * r + 1, 2 * c + 1
            direita = c + 1 < colunas and mat[r][c + 1] == 15
            baixo = r + 1 < linhas and mat[r + 1][c] == 15
            if direita:
                grelha[gr][gc + 1] = PADRAO_42
            if baixo:
                grelha[gr + 1][gc] = PADRAO_42
            if direita and baixo and mat[r + 1][c + 1] == 15:
                grelha[gr + 1][gc + 1] = PADRAO_42

    # 3. Entrada e saída (têm prioridade sobre o padrão 42)
    if entrada is not None:
        grelha[2 * entrada[0] + 1][2 * entrada[1] + 1] = ENTRADA
    if saida is not None:
        grelha[2 * saida[0] + 1][2 * saida[1] + 1] = SAIDA

    # 4. Medidas para centrar tudo no terminal
    largura_maze = len(grelha[0]) * 2
    largura_term = shutil.get_terminal_size((80, 24)).columns
    margem = " " * max(0, (largura_term - largura_maze) // 2)

    # 5. Cabeçalho
    titulo = "A - M A Z E - I N G"
    regua = "─" * largura_maze
    print()
    print(_centrar(NEGRITO + CIANO + titulo + RESET, len(titulo), largura_term))
    print(margem + APAGADO + regua + RESET)
    print()

    # 6. Labirinto: uma string por linha, dois espaços por posição
    for linha in grelha:
        texto = ""
        for tipo in linha:
            cor = CORES[tipo]
            texto += (cor + "  " + RESET) if cor else "  "
        print(margem + texto)
        time.sleep(0.1)

    # 7. Rodapé com legenda
    print()
    print(margem + APAGADO + regua + RESET)
    itens = []
    if entrada is not None:
        itens.append(_item_legenda(ENTRADA, "Entrada"))
    if saida is not None:
        itens.append(_item_legenda(SAIDA, "Saída"))
    itens.append(_item_legenda(PADRAO_42, "42"))
    separador = "   "
    legenda = separador.join(i[0] for i in itens)
    comprimento = sum(i[1] for i in itens) + len(separador) * (len(itens) - 1)
    print(_centrar(legenda, comprimento, largura_term))
    print()