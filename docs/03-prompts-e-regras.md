# 3. Prompts e Regras de Comportamento

O Redija não chama nenhuma API de IA generativa, então não existe um "prompt de sistema" enviado a um modelo de linguagem. Em vez disso, o comportamento do assistente é definido por **regras fixas de decisão** (implementadas em [`src/motor_busca.py`](../src/motor_busca.py)) e por **templates de resposta** (implementados em [`src/templates_resposta.py`](../src/templates_resposta.py)). Esta página documenta essas regras — elas cumprem o mesmo papel que um prompt cumpriria: orientar como a resposta é formada.

## Regras de comportamento

1. **Nunca inventar informação.** O assistente só responde com o texto literal de uma entrada da base de conhecimento. Ele nunca gera texto novo combinando ou extrapolando informações.
2. **Admitir quando não sabe.** Cada pergunta recebe um "score" de relevância (coeficiente de Dice) contra cada entrada da base. Só respostas com score acima de `LIMIAR_PADRAO = 0.2` são usadas; abaixo disso, o assistente responde honestamente que não tem informação suficiente, em vez de arriscar uma entrada pouco relacionada.
3. **Sempre citar a fonte.** Toda resposta encontrada inclui o campo `fonte` da entrada usada, para transparência sobre a origem da informação.
4. **Sinalizar tópicos relacionados.** Se as duas entradas mais relevantes tiverem scores muito próximos (diferença menor que `LIMIAR_EMPATE = 0.05`), a resposta cita o segundo tópico como "também pode ser útil", em vez de escolher arbitrariamente só um.
5. **Tom consistente.** Saudação e despedida são acolhedoras; respostas técnicas são diretas e objetivas, sem se estender além do necessário.
6. **Nunca travar em entrada inesperada.** Pergunta vazia, comando desconhecido ou pergunta fora do escopo sempre recebem uma resposta guiando o próximo passo (ex.: sugerir `topicos` ou `ajuda`), nunca um erro cru.

## Como isso vira código

- `motor_busca.tokenizar()` normaliza e limpa a pergunta (minúsculas, sem acento, sem stopwords em português).
- `motor_busca.calcular_score()` mede a sobreposição entre os tokens da pergunta e os tokens de cada entrada (palavras-chave + tópico + pergunta-chave), usando o coeficiente de Dice: `2 × |interseção| / (|tokens da pergunta| + |tokens da entrada|)`.
- `motor_busca.buscar()` aplica a regra 2 (limiar mínimo) e devolve até 2 resultados ordenados por score.
- `templates_resposta.py` implementa as regras 3, 4 e 5 na formatação final da resposta.

## Por que esse desenho

Um assistente baseado em busca por palavras-chave, em vez de um LLM, é mais previsível e barato de rodar (sem custo de API, sem internet), mas troca fluência por precisão limitada — por isso as regras 1 e 2 (nunca inventar, admitir quando não sabe) são as mais importantes do projeto: são elas que evitam que as limitações da busca virem respostas erradas apresentadas com confiança.
