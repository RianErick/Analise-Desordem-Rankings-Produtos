
def contar_inversoes_ingenuo(ranking):
    quantidade = 0
    tamanho = len(ranking)

    for i in range(tamanho):
        for j in range(i + 1, tamanho):
            if ranking[i] > ranking[j]:
                quantidade += 1

    return quantidade
