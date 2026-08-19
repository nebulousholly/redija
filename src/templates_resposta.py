"""Templates de resposta do Redija.

Como o assistente não chama nenhuma IA generativa, estas funções fazem o
papel que um "prompt" faria: definem o tom, a estrutura e as regras de
como cada tipo de situação é respondida. As regras completas estão
documentadas em docs/03-prompts-e-regras.md.
"""

from motor_busca import LIMIAR_EMPATE, Resultado


def formatar_boas_vindas() -> str:
    return (
        "Redija: Oi! Eu sou o Redija, seu assistente de estudos para a redação do ENEM.\n"
        "Pode perguntar sobre estrutura de texto, competências, repertório, revisão ou "
        "organização de estudos. Digite 'ajuda' para ver os comandos ou 'topicos' para "
        "ver tudo que eu sei responder."
    )


def formatar_ajuda() -> str:
    return (
        "Comandos disponíveis:\n"
        "  ajuda      - mostra esta mensagem\n"
        "  topicos    - lista os assuntos que eu sei responder\n"
        "  historico  - mostra as perguntas feitas nesta sessão\n"
        "  sair       - encerra a conversa\n"
        "Ou digite qualquer dúvida sobre redação do ENEM ou organização de estudos."
    )


def formatar_resposta_encontrada(resultado: Resultado, relacionado: Resultado | None = None) -> str:
    texto = f"Sobre **{resultado.entrada['topico']}**:\n\n{resultado.entrada['resposta']}\n\n(Fonte: {resultado.entrada['fonte']})"
    if relacionado:
        texto += (
            f"\n\nTambém pode ser útil: '{relacionado.entrada['topico']}'. "
            "Pergunte especificamente sobre isso se quiser saber mais."
        )
    return texto


def formatar_resposta_nao_encontrada(pergunta: str) -> str:
    return (
        "Não encontrei uma resposta confiável para isso na minha base de conhecimento ainda "
        "— prefiro te avisar a chutar. Tenta reformular a pergunta ou digite 'topicos' "
        "para ver os assuntos que eu sei responder."
    )


def formatar_lista_topicos(base: list[dict]) -> str:
    linhas = [f"  - {entrada['topico']}" for entrada in base]
    return "Tópicos que eu sei responder:\n" + "\n".join(linhas)


def deve_citar_relacionado(resultados: list[Resultado]) -> bool:
    if len(resultados) < 2:
        return False
    return (resultados[0].score - resultados[1].score) < LIMIAR_EMPATE
