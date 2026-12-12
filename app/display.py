import time


def display_compacto(mat: list[list[int]]) -> None:
    for linha in mat:
        # 1. Desenha o topo (parede Norte = bit 1)
        topo = ""
        for celula in linha:
            topo += "+---" if (celula & 1) else "+   "
        for data in topo:
            print(data, end="", flush=True)
            time.sleep(0.001)
        print("+")
        time.sleep(0.001)
        #print(topo + "+")

        # 2. Desenha o meio (parede Oeste = bit 8)
        meio = ""
        for celula in linha:
            parede_esq = "|" if (celula & 8) else " "
            conteudo = "###" if celula == 15 else "   "
            meio += parede_esq + conteudo
        # Fecha a borda direita da última célula (parede Este = bit 2)
        meio += "|" if (linha[-1] & 2) else " "
        for data in meio:
            print(data, end="", flush=True)
            time.sleep(0.001)
        print()
        time.sleep(0.001)
        # print(meio)

    # 3. Desenha o fundo da última linha da matriz (parede Sul = bit 4)
    fundo = ""
    for celula in mat[-1]:
        fundo += "+---" if (celula & 4) else "+   "
    for data in fundo:
        print(data, end="", flush=True)
        time.sleep(0.001)
    print("+")
    time.sleep(0.001)
    # print(fundo + "+")
