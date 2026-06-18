import statistics
import time
from pathlib import Path

import matplotlib.pyplot as plt

from algoritmos import contar_inversoes_divisao_conquista, contar_inversoes_ingenuo
from gerador_entradas import (
    gerar_conjunto_entradas,
    gerar_ranking_quase_ordenado,
)


REPETICOES = 10
TAMANHOS_DIVISAO_CONQUISTA = list(range(1_000, 100_001, 2_000))
TAMANHOS_INGENUO = list(range(1_000, 10_001, 180))
PASTA_RESULTADOS = Path("resultados")


def gerar_valores_espacados(inicio, fim, quantidade):
    if quantidade == 1:
        return [int(inicio)]
    passo = (fim - inicio) / (quantidade - 1)
    return [int(round(inicio + i * passo)) for i in range(quantidade)]


def medir_tempo(funcao, ranking):
    inicio = time.perf_counter()
    resultado = funcao(ranking)
    fim = time.perf_counter()
    return resultado, fim - inicio


def verificar_corretude(tamanhos_teste=None):
    if tamanhos_teste is None:
        tamanhos_teste = [10, 50, 100, 500, 1_000, 5_000]

    print("=" * 60)
    print("VERIFICACAO DE CORRETUDE")
    print("=" * 60)

    total_testes = 0
    total_corretos = 0

    for tamanho in tamanhos_teste:
        entradas = gerar_conjunto_entradas(tamanho, REPETICOES, semente_base=tamanho * 100)

        for indice, ranking in enumerate(entradas, start=1):
            resultado_ingenuo = contar_inversoes_ingenuo(ranking)
            resultado_divisao = contar_inversoes_divisao_conquista(ranking)
            iguais = resultado_ingenuo == resultado_divisao

            total_testes += 1
            if iguais:
                total_corretos += 1
            else:
                print(
                    f"ERRO: tamanho={tamanho}, entrada={indice}, "
                    f"ingenuo={resultado_ingenuo}, divisao={resultado_divisao}"
                )

    print(f"Testes realizados: {total_testes}")
    print(f"Testes corretos: {total_corretos}")
    print(f"Taxa de acerto: {100 * total_corretos / total_testes:.1f}%")
    print()


def executar_experimento_tempo(tamanhos, nome_algoritmo, funcao):
    tempos_medios = []
    desvios_padrao = []

    print(f"Executando experimento: {nome_algoritmo}")

    for tamanho in tamanhos:
        entradas = gerar_conjunto_entradas(tamanho, REPETICOES, semente_base=tamanho)
        tempos = []

        for ranking in entradas:
            _, tempo = medir_tempo(funcao, ranking)
            tempos.append(tempo)

        media = statistics.mean(tempos)
        desvio = statistics.stdev(tempos) if len(tempos) > 1 else 0.0
        tempos_medios.append(media)
        desvios_padrao.append(desvio)

        print(f"  n={tamanho:>6} | media={media:.6f}s | desvio={desvio:.6f}s")

    print()
    return tempos_medios, desvios_padrao


def salvar_grafico_comparacao(
    tamanhos_ingenuo,
    medias_ingenuo,
    desvios_ingenuo,
    tamanhos_divisao,
    medias_divisao,
    desvios_divisao,
    pasta_saida,
):
    pasta_saida.mkdir(parents=True, exist_ok=True)

    figura, eixos = plt.subplots(1, 2, figsize=(14, 5))

    eixos[0].errorbar(
        tamanhos_divisao,
        medias_divisao,
        yerr=desvios_divisao,
        fmt="-o",
        markersize=3,
        capsize=2,
        label="Divisao e Conquista O(n log n)",
    )
    eixos[0].set_title("Divisao e Conquista (1.000 a 100.000)")
    eixos[0].set_xlabel("Tamanho da entrada (n)")
    eixos[0].set_ylabel("Tempo medio de execucao (s)")
    eixos[0].grid(True, alpha=0.3)
    eixos[0].legend()

    eixos[1].errorbar(
        tamanhos_ingenuo,
        medias_ingenuo,
        yerr=desvios_ingenuo,
        fmt="-o",
        markersize=3,
        capsize=2,
        label="Ingenuo O(n²)",
    )
    limite = tamanhos_ingenuo[-1]
    tamanhos_divisao_comum = [t for t in tamanhos_divisao if t <= limite]
    medias_divisao_comum = [
        media for tamanho, media in zip(tamanhos_divisao, medias_divisao) if tamanho <= limite
    ]
    eixos[1].errorbar(
        tamanhos_divisao_comum,
        medias_divisao_comum,
        fmt="-s",
        markersize=3,
        capsize=2,
        label="Divisao e Conquista O(n log n)",
    )
    eixos[1].set_title("Comparacao na faixa comum (1.000 a 10.000)")
    eixos[1].set_xlabel("Tamanho da entrada (n)")
    eixos[1].set_ylabel("Tempo medio de execucao (s)")
    eixos[1].grid(True, alpha=0.3)
    eixos[1].legend()

    figura.tight_layout()
    caminho = pasta_saida / "grafico_comparacao_tempos.png"
    figura.savefig(caminho, dpi=150)
    plt.close(figura)
    print(f"Grafico salvo em: {caminho}")

