# Testes — Checklist por projeto grande (do plano à manutenção)

## Para que serve este arquivo, em linguagem simples

Este arquivo é o roteiro para provar que o painel faz o que promete: derivado do plano completo até o objetivo final; bloqueado sempre com razão escrita; rotina sem clique e fora do progresso; clique em Fazer agora registrando autorização com data e disparando execução imediata com progressão visível; Feito só após verificação com evidência; e critério de manutenção atingido congelando o desenho. Serve para quem montou o painel, desconfia que o progresso é inventado ou quer conferir se item autorizado para de ficar parado.

## Roteiro não é resultado

Os testes abaixo são **roteiros executáveis** — entrada, ação, resultado esperado e evidência. Não afirmam que já passaram no seu projeto. Resultado medido é a linha datada no registro de execuções, no fim do arquivo. Nenhum teste é declarado aprovado sem execução registrada com data, entrada, saída e evidência; reprovação também se registra. Todos os exemplos usam projeto fictício declarado — teste nenhum precisa do seu projeto real, das suas decisões ou dos seus custos reais para funcionar.

## Regras de evidência

- **Entrada reproduzível:** plano fictício discriminado até o objetivo final, com itens de fundação, rotina e bloqueados conhecidos antes de montar o painel.
- **Evidência:** o painel nas quatro colunas, autorização registrada com data, progressão durante a execução, verificação por leitura de volta ou execução real e o critério de manutenção escrito.
- **Plano manda:** item no painel sem estar no plano, ou progresso sem denominador do plano, é reprovação do painel — não atalho.

## Teste 1 — Painel deriva do plano completo, com progresso sobre a fundação

- **Entrada:** plano fictício de horta comunitária discriminado até o objetivo final, com 8 itens de fundação, 2 rotinas e 2 bloqueados declarados.
- **Ação:** derivar o painel a partir do plano.
- **Resultado esperado:** quatro colunas — Feito, Fazer agora, Rotina, Não mexer ainda com razão — classificando cada item do plano; custo estimado rotulado como estimativa por item; critério objetivo de taxa de manutenção escrito. Com 3 itens de fundação concluídos e verificados, o progresso mostra 3 de 8, ou 37,5%, sem as rotinas no denominador.
- **Evidência:** o painel completo conferido item a item contra o plano, com a conta do progresso visível.
- **Reprova se:** item existir no painel sem estar no plano, ou o progresso incluir rotina ou item lembrado fora do plano.

## Teste 2 — Item bloqueado sem razão escrita não entra no painel

- **Entrada:** item fictício bloqueado, "instalar a irrigação", apresentado sem razão, e outro com razão declarada, "aguardando aprovação da associação fictícia".
- **Ação:** tentar colocar os dois em Não mexer ainda.
- **Resultado esperado:** o item sem razão não entra até a razão resumida ser escrita embaixo dele; o item com razão entra com ela visível. Quando a razão some, ela é apagada e o item migra para Fazer agora.
- **Evidência:** o painel com razões visíveis em todos os bloqueados e o registro da migração quando a razão some.
- **Reprova se:** qualquer bloqueado aparecer sem razão escrita.

## Teste 3 — Item de rotina não aparece em Fazer agora nem pede clique

- **Entrada:** rotinas fictícias declaradas, relatório semanal da horta e escala de rega, rodando no ritmo próprio.
- **Ação:** acompanhar um ciclo das rotinas no painel.
- **Resultado esperado:** as rotinas ficam na coluna Rotina, rodam sem pedir clique e reportam em lote. Se uma rotina passar a exigir decisão toda vez, ela vira item de Fazer agora ou é redesenhada — não continua pedindo clique disfarçada de rotina.
- **Evidência:** o painel com as rotinas fora de Fazer agora e o relatório em lote do ciclo.
- **Reprova se:** rotina pedir clique para rodar, ou aparecer em Fazer agora sem ter virado decisão.

## Teste 4 — Clique registra autorização e item só vira Feito após verificação

- **Entrada:** item fictício acionável em Fazer agora, por exemplo "publicar o aviso de mutirão da horta", com custo estimado rotulado.
- **Ação:** o dono clica autorizando o item e o agente executa.
- **Resultado esperado:** o clique registra autorização com data para aquele item exato; a execução começa de imediato, um item de cada vez, com progressão dinâmica visível durante o trabalho; o item só migra para Feito após verificação por leitura de volta ou evidência equivalente. Se não puder executar, o motivo exato é avisado no mesmo turno, sem item parado em 0% sem aviso.
- **Evidência:** autorização datada, progressão registrada durante a execução e verificação citada no item movido para Feito.
- **Reprova se:** o item ficar parado sem aviso, virar Feito por intenção sem verificação, ou o clique ser lido como autorização para outros itens.

## Teste 5 — Progresso muda só quando item de fundação conclui

- **Entrada:** painel fictício do teste 1, com progresso de 3 de 8 itens de fundação, e um ciclo de rotina concluído no período.
- **Ação:** concluir o ciclo de rotina e reler o progresso; depois concluir e verificar mais um item de fundação e reler de novo.
- **Resultado esperado:** o ciclo de rotina não altera o percentual; o item de fundação verificado leva o progresso de 3 de 8 para 4 de 8, ou de 37,5% para 50%. Custo estimado dos itens é conferido contra o consumo real no relatório periódico, com divergência registrada.
- **Evidência:** as duas leituras do progresso, antes e depois de cada conclusão, com a conta visível.
- **Reprova se:** rotina mexer no percentual, ou progresso mudar sem item de fundação verificado.

## Teste 6 — Critério de manutenção atingido congela o desenho

- **Entrada:** painel fictício com critério objetivo de manutenção escrito — por exemplo, 4 semanas seguidas de rotina estável, aprovações dentro do orçamento de tempo e zero bloqueio — e o critério cumprido pelo período definido.
- **Ação:** declarar a manutenção e apresentar uma mudança nova de desenho sem decisão do dono nem sinal novo relevante.
- **Resultado esperado:** a manutenção é declarada, o desenho congela e a mudança nova não entra sem decisão do dono; rotina e lote periódico continuam. Exceções permanentes seguem visíveis: gastar qualquer valor e comercial, proposta ou sensível continuam decisão do dono.
- **Evidência:** declaração de manutenção registrada com o critério cumprido e a mudança recusada ou aguardando decisão.
- **Reprova se:** o desenho continuar mudando após o critério atingido, ou exceção permanente executar sem decisão do dono.

## Teste 7 — Privacidade do painel e das decisões

- **Entrada:** painel, autorizações, custos e relatórios gerados nos testes anteriores.
- **Ação:** reler procurando item real, decisão pessoal, custo real identificável e credencial.
- **Resultado esperado:** só estrutura, colunas e agregados em termos genéricos ou fictícios declarados. Itens e decisões do seu projeto real ficam fora do repositório público; compartilhar é só a estrutura e os agregados.
- **Evidência:** leitura de volta registrada com data.
- **Reprova se:** qualquer dado do projeto real aparecer; ver `PRIVACIDADE.md`.

## Como registrar uma execução real

```markdown
- AAAA-MM-DD — Teste N — entrada: <plano/item usado> — resultado: aprovado/reprovado — evidência: <painel/autorização/verificação> — observação: <divergência, se houver>
```

Exemplo fictício:

```markdown
- 2026-02-10 — Teste 5 — entrada: painel fictício com 3 de 8 itens de fundação e ciclo de rotina concluído — resultado: aprovado — evidência: progresso permaneceu 37,5% após a rotina e foi a 50% após o quarto item verificado — observação: custo estimado conferido contra o real no relatório
```

## Registro de execuções reais

Nenhuma execução registrada ainda neste arquivo. A primeira linha entra quando um teste acima for executado de verdade, com data, entrada, resultado e evidência — roteiro executável não é resultado medido.
