# Como utilizar as automações e projetos

Usar um projeto deste repositório é um procedimento curto: escolher pelo problema, ler o que o método promete e não promete, baixar a skill, adaptar com os seus dados e aprovar as ações externas uma a uma. A skill é autossuficiente — ela carrega entrevista, passo a passo, portões e limites — mas ela não conhece a sua conta, o seu critério nem a sua permissão. Essa parte é sua, e o procedimento abaixo existe para ela não ser pulada.

## Passo a passo

1. **Escolha pelo problema.** No [CATÁLOGO.md](../CATÁLOGO.md), compare categoria e dificuldade e abra o README do projeto que resolve o seu caso. Leia o exemplo preenchido e a seção de limites antes de baixar qualquer coisa.
2. **Baixe a skill e o prompt.** Na pasta do projeto, baixe `SKILL.md` e abra o `PROMPT.md` ao lado. Anexe a skill ao seu agente de IA e cole a mensagem do prompt trocando cada placeholder `<...>` pelos seus dados e critérios.
3. **Responda à entrevista de adaptação.** A skill pergunta antes de executar: funções, critérios, contas, prazos, quem aprova. Campo sem resposta conhecida fica vazio e vira pergunta quando necessário — nunca é preenchido com chute do agente.
4. **Confira a configuração.** As respostas viram configuração registrada (o `CONFIG.example.yaml` do projeto mostra o formato, só com placeholders e padrões seguros). Confira um a um: valor herdado de exemplo não é decisão sua.
5. **Aprove ação externa por ação.** Gastar, publicar, enviar em nome de alguém, candidatar-se e apagar exigem aprovação específica do conteúdo exato. Leitura e organização interna seguem o combinado na ficha.
6. **Confira o resultado na fonte.** Registro, painel e resumo se conferem por leitura de volta onde o fato mora. "Executei" sem evidência é estado não verificado, e o método manda declarar isso.

## Exemplo preenchido (fictício)

Uma pessoa fictícia que vende cerâmica quer organizar os salvos de referência dela. Ela escolhe o projeto 009 pelo catálogo, lê que a classificação depende de acesso à própria conta e que o restante sem acesso é declarado, não fingido. Baixa a skill, cola o prompt com o objetivo "classificar meus salvos em coleções de esmalte, forma e embalagem", responde à entrevista e aprova a criação das coleções antes de qualquer item ser movido. No fim, confere a contagem: itens classificados mais itens para revisar igual ao total retornado pela fonte, e os inacessíveis aparecem nomeados como inacessíveis.

## Limites e erros comuns

- Colar o prompt sem trocar placeholder: o agente deve parar e perguntar; se ele executar com `<...>` no meio, o resultado não vale.
- Tratar exemplo fictício como dado seu: números, contas e prazos dos exemplos são ilustração declarada, nunca configuração herdada.
- Aprovar "o fluxo inteiro" de uma vez: aprovação é do conteúdo exato de cada ação externa; fluxo aprovado não aprova a próxima publicação.
- Esperar resultado sem conector nem dado: sem acesso às suas contas, o agente trabalha com o que você fornecer e declara o que ficou sem verificar.
