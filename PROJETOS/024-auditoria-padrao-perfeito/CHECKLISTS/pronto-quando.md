# CHECKLISTS/pronto-quando.md — Critério de pronto

Este arquivo é o critério de pronto verificável da auditoria, item a item: o que precisa ser verdade, com evidência nomeada, para o diagnóstico estar pronto, para um lote estar pronto, para um lote com reprovação fechar e para a auditoria inteira encerrar. Ele serve para "pronto" nunca ser sensação de quem executou: cada item ou tem evidência apontável no registro, ou não está pronto. A skill autossuficiente está em [`../SKILL.md`](../SKILL.md); o modelo de registro onde a evidência mora, em [`../TEMPLATES/registro.md`](../TEMPLATES/registro.md).

## Adaptação e diagnóstico prontos

- [ ] Entrevista de adaptação respondida e registrada na configuração: coleção e denominador, padrão perfeito definido, fila externa, divisão dos lotes e recurso único, script de contagem, caminho vigiado pela CI, executor e verificador independente, registro e vitrines, exceções permanentes.
- [ ] Padrão perfeito escrito com concretude que reprova arquivo: registro fácil (o que é, para que serve, como usar, exemplo preenchido completo sem placeholder) e registro técnico (mecanismo, limites com caso concreto, evidência); genérico adaptável por placeholders, nunca raso.
- [ ] Coleção contada inteira na fonte por script: itens, arquivos, palavras, estrutura presente e faltante, placeholders soltos, padrões proibidos, links internos e contagens das vitrines contra a fonte.
- [ ] Falha de leitura do script registrada como novidade, com o arquivo lido manualmente ou nomeado como não conferido — nenhuma falha virou silêncio nem "tudo bem".
- [ ] Amostra representativa lida por inteiro, com onde está forte e onde está raso registrados por tipo de defeito.
- [ ] Limite da amostragem declarado com o não lido em número: amostragem não é leitura letra por letra, e nenhum percentual de qualidade do todo foi extrapolado da amostra.
- [ ] Fila externa criada por projeto, arquivo e critério, dividida em lotes por tipo e impacto, com a soma dos arquivos dos lotes fechando o denominador da coleção, cada arquivo em exatamente um lote.
- [ ] Pasta legada, candidato futuro e item de exceção nomeados na fila, fora do denominador ou aguardando decisão, nenhum invisível.

## Lote pronto

- [ ] Lote anterior no mesmo recurso fechado, ou pausado com motivo registrado na fila; nenhuma frente paralela reescrevendo o mesmo recurso.
- [ ] Cada arquivo do lote lido por inteiro como estava publicado, com os vizinhos dos quais depende, antes da reescrita — nada reescrito a partir de resumo ou memória.
- [ ] Versão nova de cada arquivo cumpre o padrão nos dois registros: fácil com exemplo preenchido completo sem placeholder, técnico com mecanismo, limites com caso concreto e evidência.
- [ ] Coerência conferida: números que aparecem em mais de um arquivo são os mesmos e a conta fecha em todos; termos significam a mesma coisa na coleção inteira; categoria e dificuldade, quando exibidas, batem entre arquivo e vitrines.
- [ ] Conferência mecânica por script executada sobre a versão nova: palavras, placeholders fora de exemplo, padrões proibidos ausentes, links internos resolvendo, contagens contra a fonte.
- [ ] Nenhum dado pessoal nem biografia disfarçada de exemplo nos arquivos novos; documento só como máscara de X; exemplo fictício de outra área, declarado.
- [ ] Lote publicado e leitura de volta feita arquivo a arquivo: o publicado é idêntico ao preparado, sem truncamento nem arquivo esquecido.
- [ ] CI ou validador do caminho vigiado, quando o lote o toca, com resultado lido da execução daquela publicação: verde com evidência, ou vermelha pausada, diagnosticada e corrigida antes do próximo lote, ou pendência nomeada com a publicação exata a conferir — nunca verde por suposição.
- [ ] Veredito do verificador independente registrado arquivo a arquivo, por quem não executou o lote, com defeito concreto nomeado em cada reprovação e aprovados mais reprovados somando o total do lote.
- [ ] Quem executou não declarou o lote perfeito nem fechado antes do veredito.

## Lote com reprovação fechado

- [ ] Correção contém só os arquivos reprovados, corrigidos nos pontos nomeados no veredito; aprovados anteriores não reabertos sem motivo novo registrado.
- [ ] Arquivos corrigidos relidos por inteiro, conferência mecânica refeita, publicação com leitura de volta e CI conferida quando o caminho vigiado é tocado.
- [ ] Nova verificação independente só dos corrigidos, com veredito registrado; reprovação repetida volta para correção, sem média e sem maioria.
- [ ] Fechamento fecha a conta: aprovados anteriores mais corrigidos aprovados somam o total do lote.
- [ ] Tipo de cada reprovação registrado, e defeito de regra fixa convertido em conferência de script para os lotes seguintes.

## Ciclo fechado e auditoria encerrada

- [ ] Fila externa atualizada no mesmo ciclo do fechamento, com estado de cada lote visível, inclusive lote aguardando verificação ou decisão.
- [ ] Contagens recalculadas da fonte, nunca copiadas da contagem anterior somada de cabeça, e vitrines que exibem contagens atualizadas no mesmo ciclo, com a linha do que mudou.
- [ ] Candidato novo aprovado registrado na fila para já nascer no padrão perfeito com todos os arquivos; contagens só mudam no ciclo da criação, recalculadas da fonte.
- [ ] Exceção permanente encontrada com proposta exata registrada e aviso ao dono no mesmo ciclo; gasto, comercial, sensível, apagar histórico e pasta legada aguardam decisão nomeados, nenhum executado por autonomia.
- [ ] Medição agregada atualizada com denominador: arquivos aprovados sobre o total da coleção, lotes fechados sobre lotes da fila, reprovações por tipo.
- [ ] Auditoria só encerrada quando aprovados somam o denominador inteiro, cada lote está fechado com veredito registrado e cada exceção tem decisão do dono ou proposta nomeada — nenhum arquivo declarado perfeito sem ter sido lido.

## Exemplo de conferência preenchido (fictício)

Conferência fictícia do lote B da biblioteca de 8 guias de cozinha comunitária de uma associação inventada, denominador de 64 arquivos, em 2026-02-24. Associação, guias e números são fictícios:

- Adaptação e diagnóstico: entrevista registrada, padrão fácil e técnico definido, diagnóstico de 2026-02-02 com 64 arquivos e 18.240 palavras contados na fonte, 41 arquivos abaixo de 400 palavras e 23 com 400 ou mais (41 + 23 = 64), 1 falha de leitura registrada e lida manualmente, amostra de 16 arquivos com 5 fortes e 11 rasos e 48 não lidos declarados não provados; fila de 2026-02-03 com lotes de 8, 24, 16 e 16 arquivos somando os 64.
- Lote B pronto: lote A fechado antes, sem frente paralela no repositório; 24 arquivos de limites, testes e privacidade lidos por inteiro antes da reescrita; versão nova nos dois registros, exemplo preenchido sem placeholder e limites com caso concreto; script conferiu placeholders, padrões proibidos e links; publicação em 2026-02-23 com leitura de volta de 24 de 24 idênticos ao preparado; CI verde conferida na execução da publicação; verificador independente aprovou 24 de 24 em 2026-02-24, sem reprovação.
- Ciclo fechado: fila atualizada no mesmo dia, contagens recalculadas da fonte e painel exibindo 32 aprovados de 64 (8 do lote A mais 24 do lote B), medição com 2 de 4 lotes fechados e 3 reprovações históricas, uma de cada tipo, todas do lote A e já corrigidas e reverificadas. Auditoria não encerrada: faltam os lotes C e D, 32 arquivos, e a exceção da pasta legada de 14 arquivos aguarda decisão da coordenadora com proposta exata na fila.

## Exemplo que não está pronto (fictício)

Um executor fictício declara o lote C da mesma biblioteca "pronto e perfeito" em 2026-03-09, no dia da publicação, porque a leitura de volta conferiu 16 de 16 arquivos idênticos ao preparado e o script não achou placeholder nem link quebrado. Não está pronto, por três itens deste checklist: o verificador independente ainda não leu os 16 arquivos publicados, então não há veredito — quem executou declarou o próprio trabalho perfeito; a CI da publicação ainda não teve resultado lido, então verde é suposição, não evidência; e a fila e o painel continuam exibindo o estado anterior, sem o lote C registrado como aguardando. O estado correto em 2026-03-10 é o registrado: 32 aprovados, 16 aguardando verificação e conferência da CI e 16 não abertos, somando os 64 do denominador. Pronto é veredito com evidência, não publicação com confiança.

## Limites deste checklist

Checklist confere presença de evidência, não qualidade do julgamento: verificador independente pode aprovar defeito que ele e o autor compartilham como ponto cego, e todos os itens marcados não eliminam esse risco — reduzem o defeito não visto, não o zeram. Item marcado sem evidência apontável no registro é marcação, não conferência; quem audita o checklist pede a linha do registro, a execução da CI lida e a leitura de volta nomeada. E checklist não decide exceção permanente: item de gasto, comercial, sensível, histórico ou pasta legada continua aguardando o dono mesmo com todos os outros itens verdes. Detalhe em [`../LIMITACOES.md`](../LIMITACOES.md).
