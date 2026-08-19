"""Avalia o motor de busca do Redija contra um conjunto de casos de teste.

Roda cada pergunta de data/casos_teste.json contra motor_busca.buscar e
reporta métricas simples de um protótipo: Precisão@1, especificidade
(taxa de "não sei" correto) e falsos positivos.
"""

import json
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

sys.path.insert(0, str(Path(__file__).resolve().parent))

import motor_busca

CAMINHO_CASOS_TESTE = motor_busca.RAIZ_PROJETO / "data" / "casos_teste.json"


def carregar_casos_teste(caminho: Path = CAMINHO_CASOS_TESTE) -> list[dict]:
    with open(caminho, encoding="utf-8") as arquivo:
        return json.load(arquivo)


def avaliar() -> None:
    base = motor_busca.carregar_base()
    casos = carregar_casos_teste()

    acertos = 0
    erros_de_topico = 0
    falsos_nao_sei = 0
    especificidade_correta = 0
    falsos_positivos = 0
    com_resposta_esperada = 0
    sem_resposta_esperada = 0

    linhas_relatorio = []

    for caso in casos:
        pergunta = caso["pergunta"]
        esperado = caso["topico_esperado"]
        resultados = motor_busca.buscar(pergunta, base)
        obtido = resultados[0].entrada["id"] if resultados else None
        score = f"{resultados[0].score:.2f}" if resultados else "-"

        if esperado is not None:
            com_resposta_esperada += 1
            if obtido == esperado:
                acertos += 1
                status = "OK"
            elif obtido is None:
                falsos_nao_sei += 1
                status = "FALSO 'NAO SEI'"
            else:
                erros_de_topico += 1
                status = "TOPICO ERRADO"
        else:
            sem_resposta_esperada += 1
            if obtido is None:
                especificidade_correta += 1
                status = "OK (nao sei)"
            else:
                falsos_positivos += 1
                status = "FALSO POSITIVO"

        linhas_relatorio.append((pergunta, esperado or "-", obtido or "-", score, status))

    print(f"{'Pergunta':<55} {'Esperado':<22} {'Obtido':<22} {'Score':<6} Status")
    print("-" * 130)
    for pergunta, esperado, obtido, score, status in linhas_relatorio:
        pergunta_curta = (pergunta[:52] + "...") if len(pergunta) > 55 else pergunta
        print(f"{pergunta_curta:<55} {esperado:<22} {obtido:<22} {score:<6} {status}")

    precisao_em_1 = acertos / com_resposta_esperada if com_resposta_esperada else 0.0
    especificidade = especificidade_correta / sem_resposta_esperada if sem_resposta_esperada else 0.0

    print("\nResumo:")
    print(f"  Casos com resposta esperada: {com_resposta_esperada}")
    print(f"  Casos fora de escopo (esperado 'não sei'): {sem_resposta_esperada}")
    print(f"  Precisão@1: {precisao_em_1:.0%} ({acertos}/{com_resposta_esperada})")
    print(f"  Erros de tópico: {erros_de_topico}")
    print(f"  Falsos 'não sei' (limiar conservador demais): {falsos_nao_sei}")
    print(f"  Especificidade ('não sei' correto): {especificidade:.0%} ({especificidade_correta}/{sem_resposta_esperada})")
    print(f"  Falsos positivos (respondeu algo fora de escopo): {falsos_positivos}")


if __name__ == "__main__":
    avaliar()
