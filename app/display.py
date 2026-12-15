import shutil

RESET = "\033[0m"
NEGRITO = "\033[1m"
CIANO = "\033[1;36m"
APAGADO = "\033[2m"

# Cada tema é um dicionário: elemento -> número de cor ANSI (0 a 255).
# None significa "sem cor", ou seja, usa o fundo do próprio terminal.
TEMAS: dict[str, dict[str, int | None]] = {
    "classico": {
        "parede": 252, "caminho": None, "padrao": 244,
        "entrada": 170, "saida": 196,
    },
    "escuro": {
        "parede": 240, "caminho": 233, "padrao": 60,
        "entrada": 36, "saida": 160,
    },
    "azul": {
        "parede": 27, "caminho": 17, "padrao": 75,
        "entrada": 51, "saida": 214,
    },
    "verde": {
        "parede": 34, "caminho": 22, "padrao": 120,
        "entrada": 226, "saida": 196,
    },
    "colorido": {
        "parede": 135, "caminho": 235, "padrao": 214,
        "entrada": 46, "saida": 201,
    },
}

ELEMENTOS = ("parede", "caminho", "padrao", "entrada", "saida")
NOMES_LEGENDA = {"entrada": "Entrada", "saida": "Saída", "padrao": "42"}


# ---------- Cores e temas ----------

def codigo_fundo(cor: int | None) -> str:
    """Código ANSI de cor de fundo (256 cores). None = sem cor."""
    return "" if cor is None else f"\033[48;5;{cor}m"


def nomes_temas() -> list[str]:
    """Lista os nomes dos temas disponíveis."""
    return list(TEMAS)


def obter_tema(nome: str) -> dict[str, int | None]:
    """Devolve uma cópia do tema. Se o nome não existir, usa o clássico."""
    return dict(TEMAS.get(nome, TEMAS["classico"]))


def personalizar_tema(
    tema: dict[str, int | None], elemento: str, cor: int | None
) -> dict[str, int | None]:
    """Devolve um novo tema com a cor de um elemento alterada."""
    if elemento not in ELEMENTOS:
        raise ValueError(f"Elemento inválido: {elemento}")
    if cor is not None and not 0 <= cor <= 255:
        raise ValueError("A cor tem de estar entre 0 e 255")
    novo = dict(tema)
    novo[elemento] = cor
    return novo


# ---------- Construção da grelha ----------

def construir_grelha(
    mat: list[list[int]],
    entrada: tuple[int, int] | None,
    saida: tuple[int, int] | None,
) -> list[list[str]]:
    """Converte a matriz de bits numa grelha de elementos.

    Bits das paredes: Norte=1, Este=2, Sul=4, Oeste=8.
    entrada e saida são (linha, coluna) em coordenadas de célula.
    """
    linhas = len(mat)
    colunas = len(mat[0])
    grelha = [["parede"] * (2 * colunas + 1) for _ in range(2 * linhas + 1)]

    for r, linha in enumerate(mat):
        for c, celula in enumerate(linha):
            gr, gc = 2 * r + 1, 2 * c + 1

            if celula == 15:
                grelha[gr][gc] = "padrao"
                # Liga células vizinhas do 42 para os números ficarem sólidos
                direita = c + 1 < colunas and mat[r][c + 1] == 15
                baixo = r + 1 < linhas and mat[r + 1][c] == 15
                if direita:
                    grelha[gr][gc + 1] = "padrao"
                if baixo:
                    grelha[gr + 1][gc] = "padrao"
                if direita and baixo and mat[r + 1][c + 1] == 15:
                    grelha[gr + 1][gc + 1] = "padrao"
                continue

            grelha[gr][gc] = "caminho"
            if not celula & 1:  # Norte aberto
                grelha[gr - 1][gc] = "caminho"
            if not celula & 2:  # Este aberto
                grelha[gr][gc + 1] = "caminho"
            if not celula & 4:  # Sul aberto
                grelha[gr + 1][gc] = "caminho"
            if not celula & 8:  # Oeste aberto
                grelha[gr][gc - 1] = "caminho"

    # Entrada e saída têm prioridade sobre o padrão 42
    if entrada is not None:
        grelha[2 * entrada[0] + 1][2 * entrada[1] + 1] = "entrada"
    if saida is not None:
        grelha[2 * saida[0] + 1][2 * saida[1] + 1] = "saida"
    return grelha


# ---------- Desenho ----------

def _bloco(elemento: str, tema: dict[str, int | None]) -> str:
    """Um bloco de dois espaços com a cor do elemento."""
    cor = codigo_fundo(tema[elemento])
    return (cor + "  " + RESET) if cor else "  "


def _linha_legenda(
    elementos: list[str], tema: dict[str, int | None]
) -> tuple[str, int]:
    """Devolve (legenda colorida, comprimento visível)."""
    partes = []
    comprimento = 0
    for elemento in elementos:
        texto = NOMES_LEGENDA[elemento]
        partes.append(_bloco(elemento, tema) + " " + texto)
        comprimento += 2 + 1 + len(texto)
    separador = "   "
    comprimento += len(separador) * (len(partes) - 1)
    return separador.join(partes), comprimento


def _centrar(texto: str, comprimento: int, largura_terminal: int) -> str:
    margem = max(0, (largura_terminal - comprimento) // 2)
    return " " * margem + texto


def display_blocos(
    mat: list[list[int]],
    entrada: tuple[int, int] | None = None,
    saida: tuple[int, int] | None = None,
    tema: dict[str, int | None] | None = None,
) -> None:
    """Desenha o labirinto como blocos coloridos, centrado no terminal."""
    if tema is None:
        tema = obter_tema("classico")

    grelha = construir_grelha(mat, entrada, saida)
    largura_maze = len(grelha[0]) * 2
    largura_term = shutil.get_terminal_size((80, 24)).columns
    margem = " " * max(0, (largura_term - largura_maze) // 2)
    regua = APAGADO + "─" * largura_maze + RESET

    titulo = "A - M A Z E - I N G"
    print()
    print(
        _centrar(
            NEGRITO + CIANO + titulo + RESET,
            len(titulo),
            largura_term
        )
    )
    print(margem + regua)
    print()

    for linha in grelha:
        print(margem + "".join(_bloco(e, tema) for e in linha))

    print()
    print(margem + regua)
    elementos = []
    if entrada is not None:
        elementos.append("entrada")
    if saida is not None:
        elementos.append("saida")
    elementos.append("padrao")
    legenda, comprimento = _linha_legenda(elementos, tema)
    print(_centrar(legenda, comprimento, largura_term))
    print()
