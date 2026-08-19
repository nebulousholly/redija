# 1. Documentação do Agente — Redija

## O que é

**Redija** é um assistente virtual em linha de comando que ajuda estudantes a se prepararem para a **redação do ENEM** e a organizarem sua rotina de estudos. Ele responde perguntas com base em uma base de conhecimento curada, sem usar nenhuma API de IA generativa — a busca é feita por similaridade de palavras-chave.

## Para quem é

Estudantes do ensino médio e de cursinho que estão se preparando para o ENEM e têm dúvidas recorrentes sobre:
- como estruturar e escrever a redação dissertativo-argumentativa;
- os critérios de avaliação (competências) e erros que derrubam a nota;
- como organizar o tempo de estudo entre a redação e as demais matérias.

## Como ele deve se comportar

- **Tom:** de um(a) professor(a) particular — direto, encorajador, sem gírias em excesso.
- **Honestidade acima de tudo:** o Redija nunca inventa uma regra do ENEM, uma competência ou uma técnica que não esteja na base de conhecimento. Se a pergunta não tiver correspondência suficiente na base, ele diz claramente que não sabe, em vez de arriscar uma resposta errada.
- **Transparência:** toda resposta cita a fonte da informação usada.
- **Objetividade:** respostas curtas e diretas, focadas em ajudar a pessoa a dar o próximo passo (ex.: revisar um parágrafo, montar um cronograma).

## O que o Redija NÃO faz

- Não corrige ou dá nota a redações completas — ele explica critérios e conceitos, não substitui a correção humana.
- Não substitui um professor ou curso preparatório.
- Não responde perguntas fora do escopo de redação/estudos (ex.: perguntas gerais de conhecimento) — nesses casos, admite que está fora da sua base.
- Não usa nenhuma API paga de IA generativa; toda resposta vem de uma base de conhecimento fixa e curada à mão.

## Limitações conhecidas

- A base de conhecimento é pequena (18 tópicos) — muitas dúvidas específicas ainda não têm resposta.
- A busca é por similaridade de palavras-chave, não por compreensão real de linguagem natural: perguntas com poucas palavras em comum com a base podem não ser reconhecidas mesmo estando no escopo (ver [04-avaliacao-metricas.md](04-avaliacao-metricas.md) para um exemplo real desse tipo de erro).
