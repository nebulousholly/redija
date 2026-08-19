"""Aplicação funcional do Redija: um loop de conversa em linha de comando."""

import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

sys.path.insert(0, str(Path(__file__).resolve().parent))

import motor_busca
import templates_resposta

COMANDOS_SAIR = {"sair", "exit", "sair()", "quit"}


def _mostrar_historico(historico: list[tuple[str, str | None, str]]) -> None:
    if not historico:
        print("Redija: Ainda não conversamos nada nesta sessão.")
        return
    print("Redija: Histórico desta sessão:")
    for i, (pergunta, topico_id, _resposta) in enumerate(historico, start=1):
        status = topico_id if topico_id else "não encontrado"
        print(f"  {i}. \"{pergunta}\" -> {status}")


def main() -> None:
    base = motor_busca.carregar_base()
    historico: list[tuple[str, str | None, str]] = []

    print(templates_resposta.formatar_boas_vindas())

    while True:
        try:
            pergunta = input("\nVocê: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nRedija: Até a próxima redação! Bons estudos.")
            break

        if not pergunta:
            print("Redija: Pode digitar sua dúvida, ou 'ajuda' para ver os comandos.")
            continue

        comando = pergunta.lower()

        if comando in COMANDOS_SAIR:
            print("Redija: Até a próxima redação! Bons estudos.")
            break

        if comando == "ajuda":
            print(templates_resposta.formatar_ajuda())
            continue

        if comando == "topicos":
            print(templates_resposta.formatar_lista_topicos(base))
            continue

        if comando == "historico":
            _mostrar_historico(historico)
            continue

        resultados = motor_busca.buscar(pergunta, base)

        if not resultados:
            resposta = templates_resposta.formatar_resposta_nao_encontrada(pergunta)
            historico.append((pergunta, None, resposta))
        else:
            relacionado = resultados[1] if templates_resposta.deve_citar_relacionado(resultados) else None
            resposta = templates_resposta.formatar_resposta_encontrada(resultados[0], relacionado)
            historico.append((pergunta, resultados[0].entrada["id"], resposta))

        print(f"Redija: {resposta}")


if __name__ == "__main__":
    main()
