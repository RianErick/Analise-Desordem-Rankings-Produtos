import statistics
import time
from pathlib import Path

from algoritmos import contar_inversoes_divisao_conquista, contar_inversoes_ingenuo
from gerador_entradas import gerar_conjunto_entradas


REPETICOES = 10
PASTA_RESULTADOS = Path("resultados")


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
