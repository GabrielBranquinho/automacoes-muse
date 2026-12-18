# Conector: Notion

## O que é e para que serve

O Notion é a ferramenta de gestão: projetos, tarefas, decisões, incidentes e ideias em páginas e bases que a pessoa enxerga e edita. Como conector, o papel dele é ser a casa da gestão — o que está em andamento, o que foi decidido e por quê, o que quebrou e o que está na fila. Código e método moram no repositório; registro operacional mora na planilha; o Notion guarda o estado da gestão, não a verdade técnica.

## Ficha modelo (preencha com os seus dados)

- Espaço e bases: `<espaco>` com bases de `<projetos>`, `<tarefas>`, `<decisoes>`, `<incidentes>` e `<ideias>`, cada uma com o papel declarado.
- Capacidades a verificar na sua conta: leitura de página e de base, criação e atualização de item, e leitura de volta do item alterado.
- Papel na fonte única: gestão. Decisão registrada aqui aponta para a evidência (arquivo, commit, registro), não a substitui.
- Quem pode alterar o mapa de gestão: `<quem_altera>`; agente propõe e registra, dono decide prioridade.

## Exemplo preenchido (fictício)

Um ateliê de costura fictício usa três bases: Encomendas, Decisões e Incidentes. Quando uma entrega atrasa porque o tecido chegou errado, o agente cria o incidente com data e causa, atualiza a encomenda para "aguardando material" e registra a decisão da dona de trocar o fornecedor, com o motivo em uma frase. Na semana seguinte, a leitura de volta mostra os três itens coerentes entre si; se a encomenda dissesse "entregue" e o incidente continuasse aberto, a divergência apareceria na conferência em vez de virar surpresa para a cliente.

## Mecanismo e limites

- Base desatualizada mente com cara de organizada. Caso concreto: uma tarefa marcada "em andamento" depois de concluída faz o sistema cobrar o que já foi entregue; a defesa é atualizar no mesmo ciclo em que o fato muda e conferir por leitura de volta.
- Contagem de itens por base só vale com data: "14 decisões" sem data envelhece em silêncio. A ficha registra contagem como fotografia datada, nunca como estado permanente.
- Página de gestão não é cofre: senha, token, documento e dado pessoal desnecessário não entram, mesmo em página privada, porque compartilhamento muda e histórico fica.
- Automação que escreve gestão sem dono vira burocracia: item criado precisa de responsável, próximo passo e critério de saída, ou não entra.

## Segurança e testes

- Acesso mínimo por espaço e base; convidado externo só onde a gestão realmente é compartilhada.
- Teste mínimo ao ligar: criar um item de teste numa base, atualizar o status, reler e arquivar o item de teste, registrando data e resultado na ficha.
- Falha de escrita: registrar o que não foi atualizado e onde a informação ficou enquanto isso, sem declarar gestão em dia.

## Erros comuns

- Criar base nova para cada assunto até a gestão virar labirinto que ninguém atualiza.
- Registrar decisão sem apontar a evidência, transformando a base em opinião organizada.
