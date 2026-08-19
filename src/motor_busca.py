"""Motor de busca do Redija: encontra a entrada mais relevante da base de
conhecimento para uma pergunta, sem depender de nenhuma API de IA externa.
"""

import json
import re
import unicodedata
from dataclasses import dataclass
from pathlib import Path

RAIZ_PROJETO = Path(__file__).resolve().parent.parent
CAMINHO_BASE_PADRAO = RAIZ_PROJETO / "data" / "base_conhecimento.json"

STOPWORDS = {
    "a", "o", "os", "as", "de", "da", "do", "das", "dos", "em", "um", "uma",
    "e", "ou", "que", "para", "com", "por", "como", "na", "no", "nas", "nos",
    "meu", "minha", "sao", "ser", "tem", "ter", "isso", "essa", "esse",
    "sobre", "qual", "quais", "eu", "voce", "me", "vou", "posso",
}

# Score mínimo (coeficiente de Dice, 0 a 1) para considerar uma entrada
# relevante o bastante para ser usada como resposta. Abaixo disso, o
# assistente prefere admitir que não sabe a arriscar uma resposta errada.
LIMIAR_PADRAO = 0.2

# Diferença de score abaixo da qual duas entradas são tratadas como "quase
# empatadas", e a segunda é citada como tópico relacionado.
LIMIAR_EMPATE = 0.05


@dataclass
class Resultado:
    entrada: dict
    score: float


def normalizar(texto: str) -> str:
    texto = texto.lower().strip()
    texto = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode("ascii")
    return texto


def tokenizar(texto: str) -> set[str]:
    texto = normalizar(texto)
    tokens = re.findall(r"[a-z0-9]+", texto)
    return {t for t in tokens if t not in STOPWORDS and len(t) > 1}


def carregar_base(caminho: Path | str = CAMINHO_BASE_PADRAO) -> list[dict]:
    with open(caminho, encoding="utf-8") as arquivo:
        return json.load(arquivo)


def _tokens_da_entrada(entrada: dict) -> set[str]:
    texto = " ".join(entrada["palavras_chave"] + [entrada["topico"], entrada["pergunta_chave"]])
    return tokenizar(texto)


def calcular_score(pergunta_tokens: set[str], entrada_tokens: set[str]) -> float:
    if not pergunta_tokens or not entrada_tokens:
        return 0.0
    intersecao = pergunta_tokens & entrada_tokens
    return (2 * len(intersecao)) / (len(pergunta_tokens) + len(entrada_tokens))


def buscar(
    pergunta: str,
    base: list[dict],
    limiar: float = LIMIAR_PADRAO,
    top_n: int = 2,
) -> list[Resultado]:
    """Retorna as entradas mais relevantes para a pergunta, ou uma lista
    vazia se nenhuma entrada atingir o limiar de confiança."""
    pergunta_tokens = tokenizar(pergunta)
    resultados = [
        Resultado(entrada, calcular_score(pergunta_tokens, _tokens_da_entrada(entrada)))
        for entrada in base
    ]
    resultados.sort(key=lambda r: r.score, reverse=True)
    relevantes = [r for r in resultados if r.score >= limiar]
    return relevantes[:top_n]
