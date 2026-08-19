# Redija — Assistente Virtual de Redação e Estudos

Projeto para o Lab da DIO "Construa Seu Assistente Virtual Com Inteligência Artificial". O **Redija** é um assistente de linha de comando que ajuda estudantes a tirar dúvidas sobre a **redação do ENEM** e sobre **organização de estudos**, respondendo com base em uma base de conhecimento curada — **sem usar nenhuma API de IA generativa paga**.

## Como funciona (resumo)

Em vez de chamar um LLM, o Redija busca, para cada pergunta, a entrada mais parecida em uma base de conhecimento (`data/base_conhecimento.json`), usando similaridade de palavras-chave. Se nenhuma entrada for relevante o suficiente, ele admite honestamente que não sabe, em vez de inventar uma resposta. Essa regra é o coração do projeto — veja o porquê em [docs/03-prompts-e-regras.md](docs/03-prompts-e-regras.md).

## Como rodar

Requer apenas Python 3.9+ (sem instalação de dependências — só biblioteca padrão).

```
python src/assistente.py
```

### Exemplo de conversa

```
Redija: Oi! Eu sou o Redija, seu assistente de estudos para a redação do ENEM.
Pode perguntar sobre estrutura de texto, competências, repertório, revisão ou
organização de estudos. Digite 'ajuda' para ver os comandos ou 'topicos' para
ver tudo que eu sei responder.

Você: Como funciona a técnica pomodoro?
Redija: Sobre **Técnica pomodoro**:

A técnica pomodoro consiste em estudar em blocos de 25 minutos de foco total
(sem celular), seguidos de 5 minutos de pausa; a cada 4 blocos, uma pausa
maior de 15 a 30 minutos. [...]

(Fonte: Boas práticas de organização de estudos, adaptado)

Você: qual a capital da frança?
Redija: Não encontrei uma resposta confiável para isso na minha base de
conhecimento ainda — prefiro te avisar a chutar. Tenta reformular a pergunta
ou digite 'topicos' para ver os assuntos que eu sei responder.

Você: sair
Redija: Até a próxima redação! Bons estudos.
```

Comandos disponíveis dentro da conversa: `ajuda`, `topicos`, `historico`, `sair`.

## Rodando a avaliação

```
python src/avaliacao.py
```

Roda 12 perguntas de teste contra o motor de busca e reporta Precisão@1, especificidade e falsos positivos. Resultado real da última execução: **Precisão@1 90%, especificidade 100%, 0 falsos positivos** — detalhes em [docs/04-avaliacao-metricas.md](docs/04-avaliacao-metricas.md).

## Estrutura do projeto

```
README.md
docs/
  01-documentacao.md      -> o que o assistente faz, para quem, como se comporta
  02-base-conhecimento.md -> formato e critérios da base de conhecimento
  03-prompts-e-regras.md  -> regras que orientam as respostas (substituem um "prompt" de LLM)
  04-avaliacao-metricas.md-> metodologia e resultados da avaliação
  pitch.md                -> problema, solução, público, diferencial
data/
  base_conhecimento.json  -> 18 tópicos sobre redação ENEM e organização de estudos
  casos_teste.json        -> 12 perguntas de teste usadas na avaliação
src/
  motor_busca.py          -> busca por similaridade de palavras-chave (sem LLM)
  templates_resposta.py   -> formatação das respostas (boas-vindas, ajuda, "não sei" etc.)
  assistente.py           -> loop de conversa em linha de comando
  avaliacao.py            -> roda os casos de teste e imprime as métricas
```

## Os 6 passos do desafio, no projeto

1. **Documentação** → [docs/01-documentacao.md](docs/01-documentacao.md)
2. **Base de Conhecimento** → [docs/02-base-conhecimento.md](docs/02-base-conhecimento.md) + [data/base_conhecimento.json](data/base_conhecimento.json)
3. **Prompts** → [docs/03-prompts-e-regras.md](docs/03-prompts-e-regras.md)
4. **Aplicação Funcional** → [src/assistente.py](src/assistente.py) (rode com `python src/assistente.py`)
5. **Avaliação e Métricas** → [docs/04-avaliacao-metricas.md](docs/04-avaliacao-metricas.md) (rode com `python src/avaliacao.py`)
6. **Pitch** → [docs/pitch.md](docs/pitch.md)
