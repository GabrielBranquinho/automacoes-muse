# PROMPT — Auditoria de padrão perfeito por lotes

Mensagem pronta para colar no seu agente de IA junto com a [`SKILL.md`](SKILL.md) desta pasta. Ela serve para o agente adotar o método na sua coleção concreta: diagnosticar contando na fonte e lendo amostras representativas, montar a fila externa em lotes, executar um lote por vez com leitura inteira antes de reescrever, publicar com leitura de volta, passar por verificador independente antes de declarar pronto e manter fila, contagens e vitrines atualizadas no mesmo ciclo.

## Como usar

1. Anexe a [`SKILL.md`](SKILL.md) ao agente (Muse, Claude Code ou outra IA).
2. Copie o texto da seção "Texto copiável" e troque cada placeholder `<...>` pelos seus dados: qual é a coleção, qual é o padrão perfeito, onde a fila externa mora, quem verifica.
3. Placeholder sem resposta conhecida não se inventa: deixe a pergunta para o agente fazer na entrevista de adaptação, e responda você — ou registre "a definir".
4. O agente deve fazer a entrevista e o diagnóstico antes de reescrever qualquer arquivo. Se ele começar reescrevendo sem denominador contado, sem fila externa e sem verificador independente nomeado, o método já foi furado no primeiro lote.

## Placeholders

- `<colecao>` — a coleção concreta a auditar e elevar.
- `<colecao_e_padrao_perfeito>` — a coleção, onde ela mora, o que conta no denominador e o padrão perfeito definido que cada arquivo precisa cumprir.
- `<onde_fila_externa>` — onde mora a fila por projeto, arquivo e critério, quem lê e quem atualiza.
- `<criterio_lotes_e_recurso_unico>` — como os lotes se dividem por tipo e impacto e qual recurso só aceita um lote por vez.
- `<script_contagem_e_conferencias>` — o que o script conta e confere, e o destino de uma falha de leitura.
- `<caminho_vigiado_ci_e_validador>` — caminho que dispara CI ou validador, quem lê o resultado após cada lote e o que pausa o processo.
- `<quem_executa_e_quem_verifica>` — quem executa cada lote e quem é o verificador independente.
- `<onde_registro_e_vitrines>` — onde ficam diagnóstico, vereditos e medição, e quais vitrines exibem contagens.
- `<excecoes_permanentes>` — o que nunca executa sem decisão sua, incluindo gasto, comercial ou sensível, apagar histórico e pasta legada.

## Texto copiável (placeholders)

```text
Anexei a skill "Auditoria de padrão perfeito por lotes". Aplique o
método à coleção <colecao>, seguindo as regras da skill durante toda
a tarefa. Antes de reescrever qualquer arquivo, faça a entrevista de
adaptação da skill e registre as respostas nesta configuração:

auditoria:
  colecao_e_padrao_perfeito: "<colecao_e_padrao_perfeito>"
  onde_fila_externa: "<onde_fila_externa>"
  criterio_lotes_e_recurso_unico: "<criterio_lotes_e_recurso_unico>"
  script_contagem_e_conferencias: "<script_contagem_e_conferencias>"
  caminho_vigiado_ci_e_validador: "<caminho_vigiado_ci_e_validador>"
  quem_executa_e_quem_verifica: "<quem_executa_e_quem_verifica>"
  onde_registro_e_vitrines: "<onde_registro_e_vitrines>"
  excecoes_permanentes: "<excecoes_permanentes>"

Regras que valem em todo lote:
1. Diagnóstico antes de reescrita: script conta a coleção inteira na
   fonte (itens, arquivos, palavras, estrutura, placeholders, padrões
   proibidos, links, contagens das vitrines contra a fonte) e uma
   amostra representativa é lida por inteiro para diagnosticar onde
   está forte e onde está raso. Declare o limite: amostragem não é
   leitura letra por letra, e arquivo fora da amostra continua não
   provado, nomeado em número. Falha de leitura do script é novidade
   registrada, nunca "tudo bem" sobre o que não foi lido.
2. O trabalho vira fila externa por projeto, arquivo e critério,
   dividida em lotes por tipo e impacto, com a soma dos lotes fechando
   o denominador da coleção. Um lote por vez no mesmo recurso, sem
   frentes paralelas; ideia ou candidato novo surgido no meio entra na
   fila, não na execução corrente.
3. Cada lote lê cada arquivo inteiro como está publicado, e os
   vizinhos dos quais ele depende, antes de reescrever. A versão nova
   cumpre o padrão perfeito nos dois registros: linguagem fácil (o que
   é, para que serve, como usar, exemplo preenchido completo sem
   placeholder) e linguagem técnica precisa (mecanismo, limites com
   caso concreto, evidência); genérico é adaptável por placeholders,
   nunca raso. Números e termos coerentes com o restante da coleção,
   conta fechando em todo arquivo onde aparece.
4. Script conta e confere o mecânico (palavras, placeholders, padrões
   proibidos, links internos, contagens contra a fonte); você julga
   qualidade e significado lendo. Publique o lote e faça leitura de
   volta do publicado, arquivo a arquivo, conferindo identidade com o
   preparado.
5. Quem executa não verifica o próprio trabalho: lote só é declarado
   pronto depois do veredito do verificador independente sobre o
   publicado, arquivo a arquivo. Reprovação gera lote de correção só
   dos reprovados, com nova verificação só dos corrigidos; aprovados
   anteriores não se reabrem sem motivo registrado.
6. Lote que toca o caminho vigiado pela CI ou pelo validador só
   completa com o resultado da conferência lido. CI vermelha pausa,
   diagnostica e corrige antes do próximo lote; CI verde só se
   declara com evidência da execução daquela publicação. Sem rota de
   leitura do resultado, registre pendência nomeada com a publicação
   exata a conferir.
7. Fila externa, contagens recalculadas da fonte e vitrines são
   atualizadas no mesmo ciclo em que cada lote fecha. Candidato novo
   aprovado entra na fila e já nasce no padrão perfeito, com todos os
   arquivos, em vez de nascer raso para elevar depois.
8. Exceções permanentes nunca executam por autonomia, nem como efeito
   colateral de um lote: gastar qualquer valor e assunto comercial,
   proposta ou sensível são minha decisão; apagar histórico, reescrever
   o passado e mexer em pasta legada só com decisão expressa minha.
   Nesses casos, entregue proposta exata registrada na fila e me avise
   no mesmo ciclo.
9. Medição agregada sempre com denominador: arquivos aprovados sobre
   o total da coleção, lotes fechados sobre lotes da fila,
   reprovações por tipo. Número sem denominador e sem fonte conferida
   não se afirma; sem conferência, declare "não conferido".
```

## Exemplo preenchido (fictício)

A coordenadora fictícia de uma associação de cozinha comunitária cola a mensagem com os placeholders trocados pelos dados da biblioteca dela. Os valores abaixo são fictícios e mostram o formato preenchido; não copie como se fossem seus:

```text
Anexei a skill "Auditoria de padrão perfeito por lotes". Aplique o
método à coleção biblioteca pública de guias da associação Panela
Comum, seguindo as regras da skill durante toda a tarefa. Antes de
reescrever qualquer arquivo, faça a entrevista de adaptação da skill
e registre as respostas nesta configuração:

auditoria:
  colecao_e_padrao_perfeito: "biblioteca de 8 guias de cozinha
    comunitária no repositório público da associação, 8 arquivos por
    guia, denominador de 64 arquivos nas pastas mais 4 vitrines;
    padrão: cada arquivo diz o que é, para que serve, como usar e traz
    exemplo preenchido completo sem placeholder, mais mecanismo
    preciso, limites com caso concreto e evidência; genérico
    adaptável, nunca raso"
  onde_fila_externa: "arquivo de fila da auditoria no espaço interno
    da associação, por guia, arquivo e critério, com estado de cada
    lote; a equipe lê, quem executa atualiza no mesmo ciclo"
  criterio_lotes_e_recurso_unico: "lotes por tipo de arquivo: A
    registros (8), B limites, testes e privacidade (24), C guia
    principal e README (16), D configuração e checklist (16), somando
    os 64; um lote por vez no repositório da biblioteca, sem frente
    paralela"
  script_contagem_e_conferencias: "script local conta arquivos,
    palavras, placeholders, padrões proibidos e links internos e
    compara as contagens das vitrines com a fonte; falha de leitura
    vira novidade registrada e leitura manual do arquivo"
  caminho_vigiado_ci_e_validador: "CI do repositório vigia a pasta dos
    guias; quem executa lê o resultado após cada lote que a toca;
    vermelha pausa e corrige antes do próximo lote"
  quem_executa_e_quem_verifica: "agente executa cada lote; uma pessoa
    da equipe que não executou o lote lê o publicado e aprova ou
    reprova arquivo a arquivo"
  onde_registro_e_vitrines: "registro da auditoria no mesmo espaço
    interno; vitrines são índice, catálogo, painel e histórico da
    biblioteca, atualizadas no mesmo ciclo de cada lote fechado"
  excecoes_permanentes: "gastar, parceria comercial, assunto sensível,
    apagar histórico e a pasta legada de receitas antigas só com
    decisão da coordenadora, com proposta exata na fila"
```

Com essa configuração, o caso fictício andou assim: diagnóstico em 2026-02-02 contou 64 arquivos e 18.240 palavras na fonte, com 41 arquivos abaixo de 400 palavras e 23 com 400 ou mais, 1 falha de leitura registrada e lida manualmente, e amostra de 16 arquivos mostrando 5 fortes e 11 rasos, com 48 não lidos declarados não provados. A fila de 2026-02-03 fechou em 8 + 24 + 16 + 16 = 64. O lote A, publicado em 2026-02-09, teve CI vermelha por link quebrado, corrigida com CI verde conferida em 2026-02-10, e veredito de 5 aprovados e 3 reprovados em 2026-02-11; a correção só dos 3, publicada em 2026-02-13, foi aprovada em nova verificação em 2026-02-16, fechando o lote com 8 de 8. O lote B foi aprovado por inteiro, 24 de 24, em 2026-02-24, com o painel atualizado no mesmo ciclo para 32 aprovados de 64. Um guia novo de caldos e fundos, aprovado em 2026-02-20, entrou na fila depois do lote D para já nascer no padrão perfeito. O lote C, publicado em 2026-03-09, aguardava verificação e conferência da CI em 2026-03-10, com o estado fechando em 32 aprovados mais 16 aguardando mais 16 não abertos, igual aos 64 do denominador.

## Limites deste prompt

O prompt instala as regras no agente, não executa a auditoria sozinho: sem padrão definido com concretude, sem fila externa mantida e sem verificador independente de verdade, o agente volta a declarar pronto a partir da própria memória, que é o defeito que o método existe para impedir. Placeholder preenchido com dado inventado contamina o diagnóstico inteiro — denominador errado produz fila errada com aparência de rigor. E o prompt não transfere as exceções permanentes: gasto, comercial, sensível, histórico e pasta legada continuam decisão do dono, mesmo que o lote fique aguardando. Detalhe em [`LIMITACOES.md`](LIMITACOES.md) e fronteira de dados em [`PRIVACIDADE.md`](PRIVACIDADE.md).
