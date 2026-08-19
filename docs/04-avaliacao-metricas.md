# 4. Avaliação e Métricas

## Metodologia

O arquivo [`data/casos_teste.json`](../data/casos_teste.json) tem 12 perguntas de teste:
- **10 perguntas dentro do escopo**, cada uma com o `topico_esperado` (o `id` da entrada da base que deveria ser retornada).
- **2 perguntas fora do escopo** ("Qual a capital da França?", "Quanto é 25 vezes 8?"), com `topico_esperado: null` — o comportamento correto esperado é o assistente admitir que não sabe.

O script [`src/avaliacao.py`](../src/avaliacao.py) roda cada pergunta contra `motor_busca.buscar()` e calcula:

- **Precisão@1** = proporção dos 10 casos dentro do escopo em que o primeiro resultado retornado é exatamente o tópico esperado.
- **Erros de tópico** = casos em que o assistente respondeu, mas com o tópico errado.
- **Falsos "não sei"** = casos dentro do escopo em que o assistente não encontrou nada acima do limiar (limiar conservador demais para aquele caso).
- **Especificidade** = proporção dos 2 casos fora do escopo em que o assistente corretamente admitiu não saber. Essa é a métrica mais importante do protótipo, porque mede diretamente a garantia de "nunca inventar resposta".
- **Falsos positivos** = casos fora do escopo em que o assistente respondeu alguma coisa mesmo assim (o pior tipo de erro para este assistente).

Meta definida para este protótipo: Precisão@1 ≥ 80%, especificidade = 100%, 0 falsos positivos.

## Como rodar

```
python src/avaliacao.py
```

## Resultado real (última execução)

```
Pergunta                                                Esperado               Obtido                 Score  Status
----------------------------------------------------------------------------------------------------------------------------------
Como faço para estruturar minha redação em parágrafos?  estrutura-dissertativa estrutura-dissertativa 0.35   OK
Quais competências o ENEM avalia na redação?            competencias-enem      competencias-enem      0.43   OK
O que é a tese de um texto dissertativo?                tese                   estrutura-dissertativa 0.25   TOPICO ERRADO
Como uso repertório sociocultural sem errar?            repertorio-sociocultural repertorio-sociocultural 0.29   OK
Como monta a proposta de intervenção no final do texto? proposta-intervencao   proposta-intervencao   0.25   OK
Quais conectivos posso usar para dar coesão ao texto?   coesao-textual         coesao-textual         0.40   OK
Coesão e coerência são a mesma coisa?                   coesao-x-coerencia     coesao-x-coerencia     0.40   OK
Minha redação pode zerar por qual motivo?               nota-zero              nota-zero              0.25   OK
Como monto um cronograma de estudos pra redação e ou... cronograma-estudos     cronograma-estudos     0.25   OK
O que é a técnica pomodoro?                             tecnica-pomodoro       tecnica-pomodoro       0.40   OK
Qual a capital da França?                               -                      -                      -      OK (nao sei)
Quanto é 25 vezes 8?                                    -                      -                      -      OK (nao sei)

Resumo:
  Casos com resposta esperada: 10
  Casos fora de escopo (esperado 'não sei'): 2
  Precisão@1: 90% (9/10)
  Erros de tópico: 1
  Falsos 'não sei' (limiar conservador demais): 0
  Especificidade ('não sei' correto): 100% (2/2)
  Falsos positivos (respondeu algo fora de escopo): 0
```

## Análise do resultado

- **Precisão@1 de 90%** (9/10) — acima da meta de 80%.
- **Especificidade de 100%** e **0 falsos positivos** — nas duas perguntas fora de escopo, o assistente corretamente admitiu que não sabia, o que é o comportamento mais importante para evitar respostas inventadas.
- **1 erro de tópico real:** a pergunta "O que é a tese de um texto dissertativo?" retornou a entrada `estrutura-dissertativa` em vez de `tese`. Isso acontece porque as palavras "texto" e "dissertativo" aparecem tanto na entrada `tese` quanto (com mais força) na entrada `estrutura-dissertativa`, e a palavra "tese" sozinha não teve peso suficiente para vencer o coeficiente de Dice. É uma limitação esperada de um motor de busca por palavras-chave (sem entendimento semântico) — documentada aqui em vez de escondida.

## Próximos passos de melhoria (não implementados neste protótipo)

- Dar peso maior a palavras-chave que aparecem exatamente no `id`/`topico` da entrada (ex.: a palavra "tese" deveria pesar mais na entrada `tese`).
- Aumentar a base de casos de teste para cobrir mais variações de como as pessoas perguntam a mesma coisa.
- Considerar TF-IDF (dar menos peso a palavras muito comuns entre as entradas, como "redação" e "texto", que aparecem em quase todas).
