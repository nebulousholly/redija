# Pitch — Redija

## Problema

Estudantes do ensino médio se preparando para a redação do ENEM têm dúvidas frequentes e repetitivas (o que é tese, como montar a proposta de intervenção, quantas linhas escrever, como organizar o tempo de estudo) mas nem sempre têm um professor disponível na hora em que a dúvida surge. Ao mesmo tempo, usar um chatbot de IA generativa genérico tem riscos: pode custar dinheiro, exige internet, e pode "alucinar" uma regra do ENEM que não existe — algo especialmente arriscado quando o assunto é um exame com critérios de correção específicos.

## Solução

O **Redija** é um assistente de linha de comando, 100% offline e gratuito, especializado em redação do ENEM e organização de estudos. Ele responde com base em uma base de conhecimento curada e pequena, sempre citando a fonte da informação, e — o mais importante — admite claramente quando não tem uma resposta confiável, em vez de inventar.

## Público

Estudantes de ensino médio e de cursinho em fase de preparação para o ENEM, que precisam de respostas rápidas e confiáveis para dúvidas pontuais de redação e de organização da rotina de estudos.

## Diferencial

- **Sem custo e sem internet:** roda inteiramente na máquina do usuário, sem chave de API nem dependência externa.
- **Honestidade como regra de design:** a métrica mais importante do projeto não é "quantas perguntas ele responde", e sim "quantas vezes ele erra dizendo algo com confiança quando não deveria" — medida e reportada em [04-avaliacao-metricas.md](04-avaliacao-metricas.md).
- **Transparência de fonte:** toda resposta indica de onde veio a informação.

## Próximos passos

- Expandir a base de conhecimento para outras áreas do ENEM (redação de outros gêneros, outras matérias).
- Melhorar o motor de busca (dar peso a palavras que aparecem no próprio tópico, considerar TF-IDF) para reduzir os erros de tópico identificados na avaliação.
- Adicionar um modo de checklist: o usuário cola um rascunho de redação e o Redija verifica, item a item, se elementos estruturais estão presentes (tese, proposta de intervenção completa, etc.) — sem dar nota, só apontando o que falta.
- Eventualmente, oferecer uma interface web simples além da linha de comando.
