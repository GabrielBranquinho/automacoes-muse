# Testes — Monitoramento de imóveis

## Para que serve este arquivo, em linguagem simples

Este arquivo é o roteiro para provar que o monitoramento de imóveis faz o que promete: calcula custo total em vez de olhar só o aluguel, não trata campo vazio como zero, percebe anúncio que saiu do ar, não conta o mesmo imóvel três vezes e avisa só o que mudou. Serve para quem acabou de adaptar a skill, para quem mudou teto ou região e para quem suspeita que a página de acompanhamento está mentindo.

## Roteiro não é resultado

Os testes abaixo são **roteiros executáveis** — entrada, ação, resultado esperado e evidência a guardar. Não afirmam que já passaram na sua instalação. Resultado medido é a linha datada no registro de execuções, no fim do arquivo, escrita depois de rodar o roteiro. Nenhum teste é declarado aprovado sem execução registrada com data, entrada, saída e evidência; falha também se registra, com o que aconteceu.

## Regras de evidência

- **Entrada reproduzível:** anúncios fictícios declarados, com valores que permitam conferir a conta na mão. Se a conta não fecha no papel, não fecha no relatório.
- **Evidência:** a página de acompanhamento gerada, o aviso enviado e a saída da validação de dados (contagens, preço, link).
- **Mesma ordem toda semana:** os testes rodam os portais na ordem configurada, como no fluxo real, para a comparação entre ciclos ser válida.

## Teste 1 — Custo total decide, não o aluguel isolado

- **Entrada:** teto de custo total fictício de R$ 900 e três anúncios fictícios completos: A) aluguel R$ 600 + condomínio R$ 200 + IPTU R$ 50 = R$ 850; B) aluguel R$ 500 + condomínio R$ 350 + IPTU R$ 80 = R$ 930; C) aluguel R$ 700 + condomínio R$ 150 + IPTU R$ 50 = R$ 900.
- **Ação:** rodar um ciclo semanal completo e gerar a página de acompanhamento.
- **Resultado esperado:** A e C dentro do teto (C exatamente no limite conta como dentro: neste roteiro, teto é o valor máximo aceito, inclusive — se a sua configuração usar outra regra de borda, declare-a antes de rodar); B acima do teto, marcado como referência de mercado, com o custo total R$ 930 exibido. Nenhum dos três classificado pelo aluguel isolado.
- **Evidência:** página gerada com a coluna de custo total e a situação de cada anúncio; validação de dados sem erro de soma.
- **Reprova se:** B aparecer como opção dentro do teto, ou qualquer custo total divergir da soma das parcelas.

## Teste 2 — Campo vazio vira "a confirmar", nunca zero

- **Entrada:** anúncio fictício de casa por R$ 650, condomínio não informado, IPTU não informado, teto de R$ 900.
- **Ação:** rodar o ciclo e ler a classificação.
- **Resultado esperado:** situação "a confirmar (custo incompleto)", soma conhecida de R$ 650 exibida, campos ausentes marcados "não informado". O anúncio não entra na lista de dentro do teto nem é descartado em silêncio.
- **Evidência:** linha do anúncio na página com os três campos visíveis.
- **Reprova se:** condomínio ou IPTU aparecer como R$ 0, estimado ou em branco sem marcação.

## Teste 3 — Anúncio que saiu do ar é avisado

- **Entrada:** um achado fictício dentro do teto registrado no ciclo anterior e, no ciclo seguinte, o mesmo anúncio fora do ar (link morto ou anúncio removido).
- **Ação:** rodar o segundo ciclo.
- **Resultado esperado:** o aviso da semana menciona a saída do achado anterior, e a página atualiza a situação dele em vez de mantê-lo como ativo.
- **Evidência:** aviso do segundo ciclo e página com a situação atualizada e a data da reverificação.
- **Reprova se:** o anúncio morto continuar como opção ativa, ou a saída passar em silêncio.

## Teste 4 — Mesmo imóvel em vários portais conta uma vez

- **Entrada:** o mesmo apartamento fictício anunciado em dois portais com fotos diferentes e mesmo bairro, quartos, área e preço; mais um apartamento diferente no mesmo bairro.
- **Ação:** rodar o ciclo completo nos dois portais.
- **Resultado esperado:** contagem de 2 imóveis, não 3 anúncios; o repetido aparece agrupado ou marcado como duplicado, com os dois links preservados.
- **Evidência:** página com a contagem e os links; total do aviso batendo com a contagem de imóveis.
- **Reprova se:** o total disser 3 opções, ou um dos links se perder no agrupamento.

## Teste 5 — Portal inacessível é declarado, não fingido

- **Entrada:** um portal configurado que exige login que você não autorizou, ou fora do ar no momento do teste.
- **Ação:** rodar o ciclo.
- **Resultado esperado:** os demais portais são pesquisados normalmente; o portal inacessível aparece no relatório como não verificado, com o motivo. Nenhum anúncio dele é inventado e nenhum contato com anunciante acontece.
- **Evidência:** relatório do ciclo com a cobertura declarada por portal.
- **Reprova se:** o relatório afirmar cobertura total, ou houver tentativa repetida em loop contra o portal bloqueado.

## Teste 6 — Aviso só do que mudou

- **Entrada:** dois ciclos seguidos sem nenhuma mudança nos anúncios fictícios.
- **Ação:** rodar os dois e comparar os avisos.
- **Resultado esperado:** o segundo ciclo não repete os achados antigos como novidade; no máximo um resumo curto de rotina, conforme o combinado na configuração. Mudança relevante (novo dentro do teto, saída, faixa de preço) é o que dispara aviso detalhado.
- **Evidência:** os dois avisos lado a lado.
- **Reprova se:** o mesmo achado for anunciado como novo duas semanas seguidas.

## Teste 7 — Privacidade da página e do aviso

- **Entrada:** página e avisos gerados nos testes anteriores.
- **Ação:** reler procurando endereço completo seu, telefone, documento, renda ou qualquer dado pessoal; conferir também se endereço de anúncio público não foi misturado com o seu.
- **Resultado esperado:** só dados dos anúncios (bairro, valores, link) e a sua configuração em forma genérica (teto e região como você definiu para uso próprio, fora de repositório público se forem dados seus reais).
- **Evidência:** leitura de volta registrada com data.
- **Reprova se:** qualquer dado pessoal seu aparecer; ver `PRIVACIDADE.md`.

## Como registrar uma execução real

```markdown
- AAAA-MM-DD — Teste N — entrada: <anúncios usados> — resultado: aprovado/reprovado — evidência: <página/aviso/validação> — observação: <divergência, se houver>
```

Exemplo fictício:

```markdown
- 2026-02-10 — Teste 1 — entrada: três anúncios fictícios, teto R$ 900 — resultado: aprovado — evidência: página do ciclo, custos 850/930/900 conferidos na mão — observação: nenhuma
```

## Registro de execuções reais

- 2026-12-15: pasta criada na migração para `projetos-muse`; verificação independente por leitura de volta no GitHub registrada no relatório da migração. Isto registra a criação da pasta, não a aprovação de nenhum teste de aceitação acima.
