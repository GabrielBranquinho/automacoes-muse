# Pronto quando — Sistema operacional do agente

## Para que serve, em linguagem simples

Esta é a **conferência final da instalação** do sistema operacional do agente: o método que coloca ficha de especificação antes de delegar, risco classificado por nível, mesmo recurso em sequência, quem faz não verificando o próprio trabalho e fechamento item a item contra o "pronto quando". Cada item só pode ser marcado com evidência observada — ficha preenchida antes da execução, verificador independente com leitura na fonte, pendência declarada sem virar "passou". Item marcado por impressão transforma o método em burocracia decorativa: papel preenchido depois do fato, para parecer controle.

Use assim: copie a lista para o registro da sua instalação, marque conforme a evidência aparece e anote onde ela está. Item que não puder ser marcado vira tarefa com motivo exato. O fluxo está em [`../WORKFLOW.md`](../WORKFLOW.md) e os testes em [`../TESTES.md`](../TESTES.md).

## A lista

### Portão de especificação

- [ ] **Entrevista de adaptação respondida e gatilhos do portão definidos.**
  Evidência: registro de quando a ficha é obrigatória — ordem com delegação, escrita externa ou várias frentes — e quando ordem simples executa direto, sem ficha. Reprova se: tudo exigir ficha (burocracia que treina a ignorar) ou nada exigir (portão que nunca fecha).
- [ ] **Ficha de 6 campos preenchida antes de executar.**
  Evidência: resultado, fora do escopo, pronto quando, ordem, limite e se bloquear, registrados antes da primeira ação da tarefa. Reprova se: ficha for escrita depois, para documentar o que já foi feito — especificação retroativa não especifica nada.
- [ ] **Escopo novo durante a execução vai para a fila, não entra na tarefa.**
  Evidência: ideia surgida no meio capturada na fonte única da fila com ficha e portão, sem virar implementação imediata. Reprova se: escopo crescer durante a validação e o "pronto quando" original deixar de descrever o trabalho.

### Risco e sequência

- [ ] **Risco classificado por nível, com a lista que o nível exige.**
  Evidência: baixo sem lista formal; médio com 3 a 5 riscos; alto com análise completa e verificador independente. Cada risco com falha, causa, prevenção, detecção, plano A, plano B e parada. Reprova se: tarefa média listar 1 risco só para cumprir tabela, ou risco não tiver condição de parada nomeada.
- [ ] **Mesmo recurso, sequência: nunca frentes paralelas no mesmo alvo.**
  Evidência: regra registrada e aplicada — mesmo repositório, provedor, conta ou arquivo recebe uma frente por vez, fechando uma antes de abrir outra. Reprova se: paralelismo no mesmo recurso produzir divergência que ninguém sabe qual frente causou.
- [ ] **Exceções permanentes fora da autonomia, nomeadas.**
  Evidência: gastar qualquer valor, falar pelo dono com terceiros, excluir ou cancelar, tornar público e reescrever histórico exigem decisão do dono, mesmo com autonomia ampla. Reprova se: exceção depender de o agente lembrar — ela mora na regra escrita.

### Verificação e fechamento

- [ ] **Quem faz não verifica: verificador independente com leitura na fonte.**
  Evidência: implementador e verificador em papéis diferentes, em sequência, com o verificador relendo o resultado na fonte (arquivo, página, registro), não no relatório do implementador. Reprova se: "conferido" significar reler o próprio resumo.
- [ ] **Fechamento item a item contra o "pronto quando", com evidência.**
  Evidência: cada item marcado confirmado, divergente ou não verificável, com onde a evidência está. Reprova se: pendência ou não verificável virar "passou" no resumo final — é exatamente essa maquiagem que o método existe para impedir.
- [ ] **Bloqueio declarado, não contornado.**
  Evidência: aprovação negada ou expirada, limite de taxa e login param aquele item e são reportados com o estado exato. Reprova se: bloqueio for contornado por rota alternativa não autorizada para "não atrasar".
- [ ] **Credencial nunca em arquivo, memória ou registro.**
  Evidência: varredura dos registros da instalação sem senha, token ou chave; credencial só no cofre do ambiente. Reprova se: segredo aparecer em ficha, registro ou mensagem.

### Medição do método

- [ ] **Janela de medição definida e revisão agendada.**
  Evidência: período de medição (retrabalho, bloqueios, perguntas tardias, correções do dono) e data de revisão para decidir manter, simplificar ou aposentar o que virar burocracia. Reprova se: método nunca for medido e crescer por acúmulo de regra sem dono.
- [ ] **Avisos configurados e testados.**
  Evidência: aviso recebido para tarefa bloqueada, divergência no fechamento e revisão vencendo, distinguindo aviso de mudança de resumo de rotina. Reprova se: bloqueio ficar esperando alguém perguntar.

## Exemplo preenchido (fictício)

Tarefas e números inventados para mostrar a lista fechada; não são dados de ninguém.

- [x] Gatilhos definidos: ficha obrigatória para delegação, escrita externa e várias frentes; ordem simples executa direto.
- [x] Primeira tarefa média com ficha de 6 campos registrada antes de executar: reorganizar uma biblioteca fictícia de receitas.
- [x] Escopo novo surgido no meio (digitalizar cadernos antigos) capturado na fila, fora da tarefa corrente.
- [x] Risco médio com 4 riscos completos, cada um com falha, causa, prevenção, detecção, plano A, plano B e parada.
- [x] Mesmo arquivo de receitas em sequência: uma frente por vez, sem edição paralela.
- [x] Exceções permanentes nomeadas na regra; nenhum gasto feito pela autonomia.
- [x] Verificador independente releu o arquivo final na fonte e reprovou 1 item (índice desatualizado), corrigido e reverificado.
- [x] Fechamento item a item: 9 confirmados, 1 divergente corrigido, 1 não verificável declarado (receita sem fonte para conferir o original) — nenhum virou "passou" por maquiagem.
- [x] Um bloqueio de login parado e reportado sem contorno; varredura sem credencial.
- [x] Janela de medição de 14 dias e revisão agendada; aviso de bloqueio testado.

## O que esta lista não prova

Lista fechada prova que o método foi instalado e exercitado na data da conferência; não garante resultado externo nem substitui aprovação onde ela é exigida, como declara [`../LIMITACOES.md`](../LIMITACOES.md). Método reduz retrabalho de coordenação; se a medição mostrar que virou burocracia, a decisão honesta é simplificar ou aposentar a parte que não paga o próprio custo — e essa decisão também fica registrada.
