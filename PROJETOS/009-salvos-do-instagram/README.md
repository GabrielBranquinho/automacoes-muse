# 009 — Organização dos posts salvos do Instagram em coleções

Salvar post é fácil; encontrar depois é o problema. Com o tempo, os salvos viram uma pilha de centenas de itens sem tema, e a receita, o exercício ou a ideia que você guardou com intenção some no meio de tudo que você salvou por impulso.

Este projeto é um método para um agente de IA **classificar os posts salvos em coleções temáticas**, sem remover nada dos salvos: cada item entra na coleção do seu tema, post ambíguo vai para uma coleção "revisar" em vez de ser classificado no chute, e o que a API oficial não alcança é declarado com número exato, em vez de o relatório fingir 100%. Serve para quem tem centenas de salvos e quer transformar a pilha em coleções consultáveis sem perder item nenhum no processo.

- Categoria: organização / redes sociais
- Dificuldade: média
- Estado: método documentado e reproduzível nesta pasta; a parte que depende de acesso logado é declarada, não fingida como concluída

## Como usar

1. Baixe [`SKILL.md`](SKILL.md) e coloque na sua IA. Ela traz entrevista de adaptação, passo a passo, portões e modelo de registro.
2. Responda à entrevista: quantas coleções e quais temas fazem sentido para você, pode remover dos salvos depois de classificar ou nunca remover, conta pessoal ou de marca e quem faz login quando a API não alcança, o que fazer com post ambíguo.
3. Ajuste [`CONFIG.example.yaml`](CONFIG.example.yaml) com as suas coleções e a sua regra de remoção, trocando cada `<...>`; credencial fica só como referência ao cofre, nunca como valor.
4. Use [`PROMPT.md`](PROMPT.md) como pedido inicial e [`WORKFLOW.md`](WORKFLOW.md) para ver o fluxo completo.
5. Confira a contagem inicial e a taxonomia de coleções antes de qualquer item ser movido: critério escrito primeiro, classificação depois.
6. Ao final, confira a leitura de volta: contagem por coleção, total classificado e restante inacessível declarado.

Sem conector oficial, você fornece a lista de salvos exportada e a IA classifica e devolve o registro; a adição às coleções continua dependendo do acesso à sua conta, feito por você ou pela via oficial.

## Exemplo de uso completo (fictício)

Contagens e temas abaixo são inventados para mostrar o método, com as contas fechando.

**Entrada.** Uma pessoa fictícia tem 412 posts salvos e define 4 coleções temáticas — receitas, treino em casa, fotografia e ideias de presente — mais a coleção "revisar" para ambíguos. Regra dela: nunca remover dos salvos.

**O que acontece.** A API oficial retorna 350 dos 412 salvos. A classificação por critério escrito distribui os 350 assim: receitas 96, treino em casa 74, fotografia 121, ideias de presente 49 e revisar 10. A soma das coleções temáticas é 96 + 74 + 121 + 49 = 340 itens classificados; somando os 10 em "revisar", fecha os 350 retornados pela API. Os outros 62 salvos (412 − 350 = 62) a API não retornou: o relatório declara "62 inacessíveis pela API, pendentes de coleta com acesso logado", em vez de anunciar organização completa. Um post fictício de bolo de cenoura com foto de treino na capa — ambíguo entre receitas e treino — vai para "revisar" com o motivo, para a dona decidir, em vez de entrar numa coleção no chute. Nenhum item é removido dos salvos: classificar adiciona à coleção, não apaga a origem.

**Resultado entregue.** Coleções temáticas criadas e conferidas por leitura de volta, 10 ambíguos esperando decisão, 62 restantes declarados com o caminho para concluir e zero item perdido.

## O que tem dentro desta pasta

- [`SKILL.md`](SKILL.md) — a regra completa: taxonomia antes de mover, critério escrito, ambíguo em "revisar", nada removido sem ordem expressa.
- [`WORKFLOW.md`](WORKFLOW.md) — o fluxo da contagem inicial à declaração do restante.
- [`PROMPT.md`](PROMPT.md) — pedido inicial reproduzível para a sua IA.
- [`CONFIG.example.yaml`](CONFIG.example.yaml) — coleções, regra de remoção e rota de coleta comentadas.
- [`TEMPLATES/registro.md`](TEMPLATES/registro.md) — modelo do registro por coleção, com exemplo preenchido e somas explicadas.
- [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md) — fechamento da organização, item a item.
- [`ANALISE/METODOLOGIA.md`](ANALISE/METODOLOGIA.md) — como medir cobertura da classificação sem inventar número.
- [`LIMITACOES.md`](LIMITACOES.md) — limites com caso concreto: API parcial, post apagado pelo autor.
- [`TESTES.md`](TESTES.md) — roteiro de testes executável com evidência esperada.
- [`PRIVACIDADE.md`](PRIVACIDADE.md) — o que nunca entra em registro público da organização.

## Como funciona por dentro

O mecanismo é **taxonomia antes de mover, com contagem que fecha**. Primeiro conta-se o total de salvos e define-se a lista de coleções com critério escrito para cada uma; só então a coleta pela API oficial registra quantos itens vieram e quantos faltam. A classificação segue o critério, e o que não se encaixa com segurança vai para "revisar" — ambiguidade declarada é melhor que tema errado silencioso. A conferência é aritmética: soma das coleções temáticas é o total classificado, mais "revisar" fecha o total retornado pela API, e a diferença para o total de salvos é o restante inacessível, nomeado com número. Adicionar à coleção nunca remove dos salvos, salvo ordem expressa contrária, porque a operação precisa ser reversível: coleção errada se desfaz, item removido e esquecido não volta.

## Limites principais

- **A API pode não retornar todos os salvos.** Caso concreto do exemplo: 350 de 412 retornados deixam 62 pendentes de acesso logado. Relatório que anuncia "100% organizado" nesse estado está mentindo com número.
- **Post pode ser apagado pelo autor** entre a contagem e a classificação, mudando os totais; a leitura de volta registra a diferença em vez de escondê-la.
- **Classificação por chute contamina a coleção.** Post ambíguo em tema errado é pior que post em "revisar", porque parece organizado e não está.
- **Login é do dono**, pelo cofre ou por ele mesmo; credencial nunca entra em registro.

Detalhe em [`LIMITACOES.md`](LIMITACOES.md).

## Critério de pronto e evidência

A organização está pronta quando: a soma das coleções temáticas mais "revisar" fecha o total retornado pela API; o restante inacessível está declarado com número e caminho para concluir; nenhum item foi removido dos salvos sem ordem expressa; a contagem por coleção foi conferida por leitura de volta. A evidência é o registro em [`TEMPLATES/registro.md`](TEMPLATES/registro.md), com critério e itens por coleção.

## Privacidade

Lista de salvos revela gosto e rotina: ela fica na sua conta e no seu registro privado, não em repositório público. Senha só como referência ao cofre. Regras completas em [`PRIVACIDADE.md`](PRIVACIDADE.md).
