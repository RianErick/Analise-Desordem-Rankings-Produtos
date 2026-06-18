
def contar_inversoes_ingenuo(ranking):
    quantidade = 0
    tamanho = len(ranking)

    for i in range(tamanho):
        for j in range(i + 1, tamanho):
            if ranking[i] > ranking[j]:
                quantidade += 1

    return quantidade


def _intercalar_e_contar(esquerda, direita):
    inversoes = 0
    resultado = []
    i = 0
    j = 0

    while i < len(esquerda) and j < len(direita):
        if esquerda[i] <= direita[j]:
            resultado.append(esquerda[i])
            i += 1
        else:
            resultado.append(direita[j])
            inversoes += len(esquerda) - i
            j += 1

    resultado.extend(esquerda[i:])
    resultado.extend(direita[j:])
    return inversoes, resultado


def _contar_inversoes_recursivo(ranking):
    if len(ranking) <= 1:
        return 0, ranking

    meio = len(ranking) // 2
    inversoes_esquerda, esquerda = _contar_inversoes_recursivo(ranking[:meio])
    inversoes_direita, direita = _contar_inversoes_recursivo(ranking[meio:])
    inversoes_mesclagem, ordenado = _intercalar_e_contar(esquerda, direita)

    total = inversoes_esquerda + inversoes_direita + inversoes_mesclagem
    return total, ordenado


def contar_inversoes_divisao_conquista(ranking):
    total, _ = _contar_inversoes_recursivo(list(ranking))
    return total
