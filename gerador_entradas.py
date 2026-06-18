import random


def gerar_ranking_aleatorio(tamanho, semente=None):
    if semente is not None:
        random.seed(semente)

    ranking = list(range(1, tamanho + 1))
    random.shuffle(ranking)
    return ranking


def gerar_ranking_quase_ordenado(tamanho, fracao_trocas, semente=None):
    if semente is not None:
        random.seed(semente)

    ranking = list(range(1, tamanho + 1))
    quantidade_trocas = int(tamanho * fracao_trocas)

    for _ in range(quantidade_trocas):
        i = random.randrange(tamanho)
        j = random.randrange(tamanho)
        ranking[i], ranking[j] = ranking[j], ranking[i]

    return ranking


def gerar_ranking_invertido(tamanho):
    return list(range(tamanho, 0, -1))


def gerar_conjunto_entradas(tamanho, repeticoes, semente_base=0):
    return [
        gerar_ranking_aleatorio(tamanho, semente=semente_base + indice)
        for indice in range(repeticoes)
    ]
