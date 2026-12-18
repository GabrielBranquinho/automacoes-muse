# Testes — Central de Monitoramento

## Para que serve este arquivo, em linguagem simples

Este arquivo é o roteiro para provar que o painel da Central faz o que promete: mostra estado com data, marca item sem evidência como "não verificado", atualiza no menor intervalo entre as automações, expõe divergência entre fontes sem maquiá-la e nunca executa a automação que está só monitorando. Serve para quem montou o painel, mudou uma automação de frequência ou desconfia de um verde permanente demais.

## Roteiro não é resultado

Os testes abaixo são **roteiros executáveis** — entrada, ação, resultado esperado e evidência. Não afirmam que já passaram na sua instalação. Resultado medido é a linha datada no registro de execuções, no fim do arquivo. Nenhum teste é declarado aprovado sem execução registrada com data, entrada, saída e evidência; reprovação também se registra.

## Regras de evidência

- **Entrada reproduzível:** automações fictícias declaradas, com frequências e registros conhecidos, para o esperado poder ser calculado antes de rodar.
- **Evidência:** o painel gerado em cada etapa, com horário de geração visível, e o registro das fontes consultadas.
- **Relógio declarado:** teste de frescor sem horário registrado não prova nada; toda evidência carrega data e hora.

## Teste 1 — Item sem evidência recente vira "não verificado"

- **Entrada:** três itens fictícios: automação A executada há 1 hora com resultado ok; automação B diária cuja última execução registrada foi há 5 dias; automação C recém-cadastrada, sem nenhuma execução.
- **Ação:** gerar o painel.
- **Resultado esperado:** A aparece ok com data; B e C aparecem como "não verificado" (ou equivalente explícito), nunca como ok. Nenhum item sem evidência recente recebe status verde.
- **Evidência:** painel gerado com os três itens e suas datas.
- **Reprova se:** B ou C aparecer como ok, ou a data da última execução estiver escondida.

## Teste 2 — Refresh segue o menor intervalo e recalcula

- **Entrada:** automações fictícias com frequências de 2 horas, 6 horas e 1 dia.
- **Ação:** gerar o painel e conferir o intervalo de atualização declarado; depois cadastrar uma automação fictícia de 15 minutos e gerar de novo; por fim, pausar essa automação e gerar outra vez.
- **Resultado esperado:** intervalo inicial de 2 horas; com a automação de 15 minutos, intervalo recalculado para 15 minutos ou justificativa registrada; ao pausá-la, o intervalo volta ao menor entre as ativas. Cada mudança fica registrada.
- **Evidência:** os três painéis ou registros de configuração, com o intervalo declarado em cada um.
- **Reprova se:** o intervalo continuar 2 horas com automação ativa de 15 minutos, sem declaração.

## Teste 3 — Refresh não executa a automação monitorada

- **Entrada:** automação fictícia com contador de execuções conhecido (por exemplo, 10 execuções registradas) e nenhum disparo agendado para o período do teste.
- **Ação:** atualizar o painel três vezes seguidas.
- **Resultado esperado:** o contador continua 10; o painel muda só o horário de geração e os estados lidos. Monitorar não é executar.
- **Evidência:** contador antes e depois, e os horários de geração dos três painéis.
- **Reprova se:** qualquer execução nova aparecer por causa do refresh.

## Teste 4 — Divergência entre fontes aparece e não é maquiada

- **Entrada:** um item fictício registrado com 12 unidades no repositório, 11 nas notas e 12 na planilha.
- **Ação:** rodar os auditores por destino e gerar o painel.
- **Resultado esperado:** a divergência aparece como item aberto, com os três valores e suas fontes, sem escolha do "número certo" pelo painel e sem correção automática nas fontes (modo sombra).
- **Evidência:** painel com a divergência datada e as fontes intactas após o teste.
- **Reprova se:** o painel exibir um número só sem mencionar a divergência, ou alguma fonte for alterada pela auditoria.

## Teste 5 — Edição manual não vira fonte de verdade

- **Entrada:** painel gerado pelo template/script com um status conhecido.
- **Ação:** alterar manualmente um status no arquivo do painel e rodar a atualização seguinte.
- **Resultado esperado:** a atualização regenera o painel a partir das fontes, sobrescrevendo a edição manual; se a edição quebrou o formato, a falha de geração é reportada como divergência ou alerta, nunca como painel congelado em silêncio.
- **Evidência:** painel antes, edição feita e painel depois, com horários.
- **Reprova se:** a edição manual sobreviver como se fosse estado da fonte, ou o painel parar de atualizar sem aviso.

## Teste 6 — Análise e auditoria em papéis separados

- **Entrada:** uma análise contínua fictícia com um erro plantado de contagem (por exemplo, total declarado 20 onde as linhas somam 19).
- **Ação:** rodar a auditoria sobre a análise, em papel separado de quem a produziu.
- **Resultado esperado:** a auditoria aponta a divergência 20 × 19 com a fonte conferida; o painel mostra análise e auditoria sem fundir os papéis. Quem produziu não aprova o próprio trabalho.
- **Evidência:** relatório da auditoria citando a contagem refeita: linhas somadas uma a uma.
- **Reprova se:** a auditoria repetir o total da análise sem recontar, ou o erro passar como "coerente".

## Teste 7 — Privacidade do painel

- **Entrada:** painel gerado nos testes anteriores, na visibilidade configurada.
- **Ação:** reler procurando dado pessoal, credencial, documento, valor privado e detalhe de rotina que a configuração declarou fora do painel.
- **Resultado esperado:** nenhum item da lista aparece; se o painel for público, ele é a versão reduzida gerada para isso, não o privado com cortes.
- **Evidência:** leitura de volta registrada com data e visibilidade conferida.
- **Reprova se:** qualquer dado proibido aparecer; ver `PRIVACIDADE.md`.

## Como registrar uma execução real

```markdown
- AAAA-MM-DD — Teste N — entrada: <itens usados> — resultado: aprovado/reprovado — evidência: <painel/registro com horário> — observação: <divergência, se houver>
```

Exemplo fictício:

```markdown
- 2026-02-10 — Teste 1 — entrada: três automações fictícias, uma sem execução há 5 dias — resultado: aprovado — evidência: painel das 09h com item marcado não verificado — observação: nenhuma
```

## Registro de execuções reais

- 2026-12-15: pasta criada na migração para `projetos-muse`; verificação independente por leitura de volta no GitHub registrada no relatório da migração. Isto registra a criação da pasta, não a aprovação de nenhum teste de aceitação acima.
