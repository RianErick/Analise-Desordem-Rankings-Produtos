from pathlib import Path


def gerar_tamanhos(inicio, fim, quantidade):
    if quantidade <= 1:
        return [int(inicio)]

    passo = (fim - inicio) / (quantidade - 1)
    return [int(round(inicio + indice * passo)) for indice in range(quantidade)]


def _escalar(valor, minimo, maximo, inicio_pixel, fim_pixel):
    if maximo == minimo:
        return (inicio_pixel + fim_pixel) / 2
    proporcao = (valor - minimo) / (maximo - minimo)
    return inicio_pixel + proporcao * (fim_pixel - inicio_pixel)


def salvar_grafico_linhas(
    caminho,
    titulo,
    eixo_x,
    series,
    rotulo_x,
    rotulo_y,
    largura=900,
    altura=500,
):
    margem_esquerda = 80
    margem_direita = 30
    margem_superior = 50
    margem_inferior = 70

    area_x = largura - margem_esquerda - margem_direita
    area_y = altura - margem_superior - margem_inferior

    min_x = min(eixo_x)
    max_x = max(eixo_x)
    todos_y = [valor for serie in series for valor in serie["valores"]]
    min_y = 0
    max_y = max(todos_y) if todos_y else 1

    cores = ["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728"]
    linhas = []
    legendas = []

    for indice, serie in enumerate(series):
        cor = cores[indice % len(cores)]
        pontos = []
        for x, y in zip(eixo_x, serie["valores"]):
            px = _escalar(x, min_x, max_x, margem_esquerda, margem_esquerda + area_x)
            py = _escalar(y, min_y, max_y, margem_superior + area_y, margem_superior)
            pontos.append(f"{px:.1f},{py:.1f}")

        linhas.append(
            f'<polyline fill="none" stroke="{cor}" stroke-width="2" points="{" ".join(pontos)}" />'
        )

        if serie.get("desvio"):
            for x, y, desvio in zip(eixo_x, serie["valores"], serie["desvio"]):
                px = _escalar(x, min_x, max_x, margem_esquerda, margem_esquerda + area_x)
                py_superior = _escalar(
                    y + desvio, min_y, max_y, margem_superior + area_y, margem_superior
                )
                py_inferior = _escalar(
                    y - desvio, min_y, max_y, margem_superior + area_y, margem_superior
                )
                linhas.append(
                    f'<line x1="{px:.1f}" y1="{py_superior:.1f}" x2="{px:.1f}" '
                    f'y2="{py_inferior:.1f}" stroke="{cor}" stroke-width="1" opacity="0.5" />'
                )

        legendas.append(
            f'<text x="{largura - 220}" y="{30 + indice * 20}" fill="{cor}" '
            f'font-size="12">{serie["nome"]}</text>'
        )

    eixo_y_ticks = []
    for tick in range(6):
        valor = min_y + (max_y - min_y) * tick / 5
        py = _escalar(valor, min_y, max_y, margem_superior + area_y, margem_superior)
        eixo_y_ticks.append(
            f'<line x1="{margem_esquerda}" y1="{py:.1f}" x2="{margem_esquerda + area_x}" '
            f'y2="{py:.1f}" stroke="#dddddd" stroke-width="1" />'
        )
        eixo_y_ticks.append(
            f'<text x="10" y="{py + 4:.1f}" font-size="11">{valor:.4f}</text>'
        )

    eixo_x_ticks = []
    quantidade_ticks = min(8, len(eixo_x))
    passo = max(1, len(eixo_x) // quantidade_ticks)
    for indice in range(0, len(eixo_x), passo):
        x = eixo_x[indice]
        px = _escalar(x, min_x, max_x, margem_esquerda, margem_esquerda + area_x)
        eixo_x_ticks.append(
            f'<text x="{px - 15:.1f}" y="{altura - 35}" font-size="11">{x}</text>'
        )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{largura}" height="{altura}">
  <rect width="100%" height="100%" fill="white"/>
  <text x="{largura / 2 - len(titulo) * 3}" y="25" font-size="16" font-weight="bold">{titulo}</text>
  <line x1="{margem_esquerda}" y1="{margem_superior + area_y}" x2="{margem_esquerda + area_x}"
        y2="{margem_superior + area_y}" stroke="black"/>
  <line x1="{margem_esquerda}" y1="{margem_superior}" x2="{margem_esquerda}"
        y2="{margem_superior + area_y}" stroke="black"/>
  <text x="{largura / 2 - 40}" y="{altura - 10}" font-size="13">{rotulo_x}</text>
  <text x="15" y="{altura / 2}" font-size="13" transform="rotate(-90 15,{altura / 2})">{rotulo_y}</text>
  {''.join(eixo_y_ticks)}
  {''.join(eixo_x_ticks)}
  {''.join(linhas)}
  {''.join(legendas)}
</svg>"""

    caminho = Path(caminho)
    caminho.parent.mkdir(parents=True, exist_ok=True)
    caminho.write_text(svg, encoding="utf-8")
