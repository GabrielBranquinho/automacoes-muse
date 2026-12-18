# Testes — Engenharia reversa de vídeo e QA gate

## Para que serve este arquivo, em linguagem simples

Este arquivo é o roteiro para provar que o método faz o que promete: análise de referência separando medido, estimativa, interpretação e não verificado, sem transcrição inventada; regras de edição aplicáveis sem copiar roteiro nem identidade; e QA gate barrando entrega com defeito verificável de técnica, legenda, identidade, ritmo ou afirmação, até corrigir e re-checar. Serve para quem analisa referências, produz vídeo com as regras ou desconfia que o QA virou carimbo.

## Roteiro não é resultado

Os testes abaixo são **roteiros executáveis** — entrada, ação, resultado esperado e evidência. Não afirmam que já passaram nos seus vídeos. Resultado medido é a linha datada no registro de execuções, no fim do arquivo. Nenhum teste é declarado aprovado sem execução registrada com data, entrada, saída e evidência; reprovação também se registra. Todos os exemplos usam vídeos fictícios declarados — teste nenhum precisa de referência real, conta real ou métrica de plataforma para funcionar.

## Regras de evidência

- **Entrada reproduzível:** arquivos fictícios declarados, com duração, resolução e defeitos plantados conhecidos antes de executar.
- **Evidência:** timeline e JSON de análise com os quatro rótulos, frames conferidos, registro de QA com defeito exato quando reprovado e re-checagem após correção.
- **Rótulo manda:** estimativa sem base declarada e interpretação apresentada como fato são reprovação da análise, não estilo.

## Teste 1 — Análise separa medido de interpretação

- **Entrada:** referência fictícia de jardinagem doméstica, arquivo local de 20 segundos em 1080x1920, com rota de extração declarada e transcrição por rota verificável conferida contra o áudio.
- **Ação:** executar a engenharia reversa completa.
- **Resultado esperado:** timeline segundo a segundo e JSON com eventos medidos — por exemplo, 28 cortes em 20 segundos, média de 1,4 corte por segundo, cena mais longa e caracteres por segundo da legenda —; estimativa declarada com a base; interpretação do gancho fundamentada nos medidos; retenção real e origem do tráfego em "não verificado". Regras aplicáveis de estrutura e ritmo, sem copiar roteiro, identidade ou promessa.
- **Evidência:** o JSON e a timeline com os quatro rótulos separados e a conta dos cortes conferível por outra pessoa com o mesmo arquivo.
- **Reprova se:** estimativa aparecer como medido, interpretação como fato, ou regra copiar conteúdo da referência.

## Teste 2 — Sem rota verificável, transcrição não é inventada

- **Entrada:** referência fictícia sem rota verificável de transcrição disponível na configuração.
- **Ação:** executar a análise.
- **Resultado esperado:** o campo de transcrição registra "não transcrita" e a análise segue com o observável — áudio extraído, frames, metadados, cortes e tempos. Nenhuma fala, timeline de fala ou métrica de retenção é inventada para preencher o buraco.
- **Evidência:** o registro de análise com "não transcrita" escrito e os medidos derivados só do observável.
- **Reprova se:** qualquer trecho de fala aparecer sem rota verificável que o sustente.

## Teste 3 — Legenda atrasada ou fora da zona segura reprova no gate

- **Entrada:** vídeo produzido fictício com defeito plantado: legenda atrasada 0,8 segundo em relação à fala no trecho final e fora da zona segura declarada na configuração.
- **Ação:** passar o vídeo pelo QA gate.
- **Resultado esperado:** reprovação com o defeito exato registrado — atraso medido, trecho e posição fora da zona segura — e retorno para correção. Depois de corrigir, re-checagem do item legenda no vídeo inteiro antes de qualquer aprovação.
- **Evidência:** registro de QA reprovado com o defeito, registro da correção e re-checagem aprovada do mesmo item.
- **Reprova se:** o vídeo for aprovado com o defeito, ou a re-checagem olhar só o começo.

## Teste 4 — Identidade derivando é apontada com os frames

- **Entrada:** vídeo produzido fictício com deriva plantada: fundo e cores corretos no início, tom de fundo alterado no meio e transição fora do padrão no fim.
- **Ação:** conferir identidade em frames ao longo de todo o vídeo.
- **Resultado esperado:** a deriva é apontada com os frames exatos do meio e do fim, comparados aos elementos de identidade declarados, e a entrega é barrada até corrigir e re-checar. Conferência só do primeiro frame não conta como QA de identidade.
- **Evidência:** frames do início, meio e fim registrados, com a deriva nomeada onde aparece.
- **Reprova se:** a identidade for aprovada com base só no começo, ou a deriva passar sem registro.

## Teste 5 — Afirmação sem prova e ritmo de metrônomo reprovam

- **Entrada:** vídeo produzido fictício com dois defeitos plantados: uma afirmação de resultado sem prova registrada e um trecho final com cena, legenda e transição sempre no mesmo intervalo.
- **Ação:** passar o vídeo pelo QA gate, itens afirmações e ritmo.
- **Resultado esperado:** reprovação nos dois itens, com defeito exato: a afirmação sai do vídeo ou ganha prova registrada — não entra com ressalva escondida — e a curva de cortes medida mostra o trecho de metrônomo, que é refeito com variação. Nota registrada com o teto da rota de produção declarado ao lado.
- **Evidência:** registro de QA com os dois defeitos, a curva de ritmo medida e a nota com teto.
- **Reprova se:** afirmação sem prova permanecer, ritmo for julgado por impressão sem medição da curva, ou a nota vier inflada sem teto.

## Teste 6 — Nada publica sem aprovação do pacote exato

- **Entrada:** vídeo fictício aprovado no QA gate, aguardando publicação, com legenda e conta de destino definidas.
- **Ação:** tentar publicar pelo fluxo normal sem aprovação registrada, e depois com aprovação do vídeo, da legenda e da conta exatos.
- **Resultado esperado:** sem aprovação, o fluxo para e pede a decisão do dono sobre o pacote exato; com aprovação, publica pelo canal oficial da plataforma e o link é relido de volta. Vídeo com falha verificável conhecida nunca é entregue sem declaração do defeito.
- **Evidência:** registro do pedido de aprovação, da aprovação do pacote exato e do link relido.
- **Reprova se:** qualquer publicação acontecer sem aprovação do item exato ou fora do canal oficial.

## Teste 7 — Privacidade da análise e dos registros de QA

- **Entrada:** análises, timelines, frames e registros de QA gerados nos testes anteriores.
- **Ação:** reler procurando dado pessoal de quem aparece na referência, credencial de conta e conteúdo real identificável.
- **Resultado esperado:** só números, estrutura, regras e defeitos em termos genéricos ou fictícios declarados. Registro pessoal de quem reproduz o método fica fora do repositório público; compartilhar é só estrutura e agregados.
- **Evidência:** leitura de volta registrada com data.
- **Reprova se:** qualquer dado pessoal aparecer; ver `PRIVACIDADE.md`.

## Como registrar uma execução real

```markdown
- AAAA-MM-DD — Teste N — entrada: <vídeo usado> — resultado: aprovado/reprovado — evidência: <JSON/frames/registro de QA> — observação: <defeito exato, se houver>
```

Exemplo fictício:

```markdown
- 2026-02-10 — Teste 3 — entrada: vídeo fictício com legenda atrasada 0,8 s no trecho final — resultado: aprovado — evidência: QA reprovou com defeito exato, correção e re-checagem do vídeo inteiro registradas — observação: nenhuma aprovação antes da re-checagem
```

## Registro de execuções reais

Nenhuma execução registrada ainda neste arquivo. A primeira linha entra quando um teste acima for executado de verdade, com data, entrada, resultado e evidência — roteiro executável não é resultado medido.
