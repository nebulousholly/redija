# 2. Base de Conhecimento

Arquivo: [`data/base_conhecimento.json`](../data/base_conhecimento.json)

## Formato

Cada entrada é um objeto JSON com estes campos:

| Campo | Tipo | Descrição |
|---|---|---|
| `id` | string | Identificador único do tópico (usado internamente e na avaliação) |
| `topico` | string | Nome legível do tópico, mostrado na resposta e na lista de tópicos |
| `pergunta_chave` | string | Uma pergunta típica que essa entrada responde (documentação + fonte de palavras para a busca) |
| `palavras_chave` | lista de strings | Palavras e expressões associadas ao tópico, usadas pelo motor de busca |
| `resposta` | string | O texto de resposta, pronto para ser exibido |
| `fonte` | string | De onde a informação foi adaptada, para transparência |

## Critérios de curadoria

As 18 entradas foram escolhidas para cobrir dois blocos de dúvidas recorrentes de quem estuda para o ENEM:

1. **Redação (13 entradas):** estrutura do texto, competências de avaliação, tese, repertório sociocultural, proposta de intervenção, coesão e coerência, parágrafo padrão, fuga ao tema, situações de nota zero, interpretação da proposta, revisão de texto, erros comuns, quantidade de linhas.
2. **Organização de estudos (5 entradas):** cronograma de estudos, técnica pomodoro, revisão espaçada, banco de repertório pessoal.

Cada entrada responde a **uma dúvida específica e autocontida** — evitamos tópicos genéricos demais (que ficariam vagos) ou específicos demais (que exigiriam uma base muito maior para o protótipo).

## Fontes

As respostas foram escritas com base em material público sobre a redação do ENEM (como a Cartilha do Participante — Redação no Enem, publicada pelo INEP) e em boas práticas conhecidas de técnicas de estudo (pomodoro, repetição espaçada). O texto de cada resposta foi **redigido/adaptado à mão** para este protótipo, não copiado literalmente — por isso a fonte é sempre citada como "adaptado", e não como uma transcrição oficial.

## Como expandir a base

Para adicionar um novo tópico, basta acrescentar um objeto no mesmo formato ao `data/base_conhecimento.json`. Vale incluir palavras-chave variadas (sinônimos, formas sem acento, singular/plural) em `palavras_chave`, já que o motor de busca depende dessa lista para encontrar a entrada certa (ver [03-prompts-e-regras.md](03-prompts-e-regras.md)).
