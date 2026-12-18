# LIMITACOES.md — O que este método não promete

Este arquivo declara o que o desenho "script na frente, agente supervisiona" não promete, limite por limite, com caso concreto fictício, mecanismo ("por que acontece") e mitigação. Serve para quem vai adotar não confundir silêncio barato com garantia de saúde — e para quem já usa saber onde o desenho fura antes de o furo aparecer na operação. Loja, valores e tempos dos casos são inventados e coerentes com o exemplo da [`SKILL.md`](SKILL.md).

## O que o método não promete

- Não promete que silêncio significa "está tudo bem": silêncio significa só que a regra fixa não detectou mudança nem falha de leitura naquela passagem.
- Não promete cobertura total: superfície que exige login interativo, captcha, julgamento ou leitura de imagem fica fora da coleta automática, declarada.
- Não promete economia fixa de tokens: a economia depende da taxa real de novidade e só se afirma com medição do seu ambiente.
- Não promete extração estável de página pública: layout muda sem aviso e a coleta daquela superfície quebra até a correção.
- Não autoriza ação externa: despertar o agente com fato não aprova gastar, publicar, responder terceiros nem corrigir superfície pública.

## Limite 1 — Mudança real fora da regra fixa passa em silêncio

- **Caso concreto (fictício):** a página de preços da loja fictícia continua exibindo R$ 180 para a revisão completa, então a regra "número igual ao esperado" fica em silêncio — mas o texto ao redor foi reescrito e agora promete prazo que a loja não cumpre. Nenhuma passagem acorda o agente, porque a pergunta mecânica continua respondendo "igual".
- **Por que acontece:** script só enxerga o que a regra sabe perguntar. Conferência de número não lê texto, conferência de texto não julga imagem, contagem não avalia qualidade. O silêncio é verdadeiro sobre a regra e falso se for lido como certificado da superfície inteira.
- **Mitigação:** auditoria periódica relendo a superfície real (não só os números da coleta) e, onde o risco justifica, leitura completa ocasional do agente em cadência declarada. O desenho corta a leitura repetida diária; ele não aposenta toda leitura.

## Limite 2 — Regra mal escrita produz silêncio falso bem comportado

- **Caso concreto (fictício):** o padrão de extração do preço foi escrito para capturar o primeiro valor em reais da página. A página ganha um banner de promoção no topo com outro preço, o padrão passa a capturar o banner — que por coincidência vale R$ 180 — e a coleta fica em silêncio enquanto o preço real da revisão muda sem ninguém saber.
- **Por que acontece:** extração por padrão de texto casa com o formato, não com o significado. Se o padrão casa no lugar errado, não há falha de leitura para acordar o agente: há um número plausível e errado sendo comparado todo dia.
- **Mitigação:** padrão de extração ancorado no contexto do valor (rótulo do item junto do número, como no exemplo do script modelo), conferência do agente na via oficial a cada despertar e auditoria periódica comparando o valor extraído com o valor visto na superfície. Taxa de silêncio de 100% por período longo é sinal para auditar, não troféu.

## Limite 3 — Nem toda superfície aceita coleta por script

- **Caso concreto (fictício):** a caixa de mensagens de clientes da loja fictícia só abre com login interativo e verificação em duas etapas. Não há coleta legítima por script ali; fingir que há significaria automatizar login contra as regras da plataforma e arriscar a conta.
- **Por que acontece:** o desenho depende de leitura mecânica legítima — página pública, arquivo local, API que você pode consultar, exportação agendada. Barreira de acesso existe para ser respeitada, não contornada por script de monitoramento.
- **Mitigação:** superfície assim entra na lista de fora da coleta, declarada com motivo, caminho alternativo e cadência (por exemplo, leitura do dono 2 vezes por semana ou exportação manual agendada). Cobertura honesta é coleta + fora declaradas fechando com o inventário — nunca cobertura fingida.

## Limite 4 — Layout muda sem aviso e a coleta quebra até a correção

- **Caso concreto (fictício):** o fornecedor reformula a página de status e o texto "operacional" vira um selo em imagem. A regra "texto contém" passa a falhar toda passagem: o agente acorda todo dia com falha de leitura até alguém atualizar a regra para o novo formato.
- **Por que acontece:** página pública não tem contrato de formato com o seu script. A defesa do desenho é a quebra aparecer como falha que acorda o agente — mas entre a mudança e a correção, aquela superfície está sem conferência válida, e o despertar repetido pode virar ruído.
- **Mitigação:** falha repetida tem desfecho com prazo: corrigir a regra para o formato novo ou declarar a superfície fora da coleta com caminho alternativo, registrando o intervalo sem conferência. O que não pode é o agente aprender a ignorar o despertar diário — ruído aceito é onde a novidade de verdade se esconde.

## Limite 5 — Superfície que muda todo dia não gera economia

- **Caso concreto (fictício):** se o formulário de pedidos da loja recebesse pedidos novos todo dia, a regra de contagem acordaria o agente nas 30 passagens do mês. O script continuaria útil (fato coletado, registro, linha de base), mas a leitura do agente aconteceria todo dia do mesmo jeito.
- **Por que acontece:** o desenho economiza nos dias sem fato. Onde há fato diário para julgar, há julgamento diário para pagar — o script não cria economia, ele só para de cobrar leitura nos dias em que não há nada para julgar.
- **Mitigação:** medir a taxa real de silêncio antes de prometer economia (ver [`ANALISE/METODOLOGIA.md`](ANALISE/METODOLOGIA.md)) e, para superfície de novidade diária, decidir conscientemente: resumo em lote em cadência menor, regra mais estreita (só acordar acima de um limiar declarado) ou aceitar o despertar diário como custo do fato diário.

## Limite 6 — Despertar com fato não é autorização para agir

- **Caso concreto (fictício):** o script acorda o agente com "preço na página R$ 195, fonte de verdade R$ 180". Corrigir a página na hora parece óbvio — mas talvez o dono tenha subido o preço e esquecido de atualizar a fonte, e "corrigir" de volta seria desfazer uma decisão comercial dele sem ele saber.
- **Por que acontece:** divergência tem dois lados e pelo menos duas explicações (superfície errada ou fonte desatualizada). O script entrega o fato; escolher a explicação e a ação é julgamento, e ação em superfície pública, gasto ou resposta a terceiro é decisão do dono.
- **Mitigação:** instrução de despertar com conferência na via oficial antes de concluir, autonomia combinada por escrito e exceções permanentes explícitas (gastar qualquer valor; decisão comercial ou sensível). O agente prepara a correção; quem aprova é o dono, pelo conteúdo exato.
