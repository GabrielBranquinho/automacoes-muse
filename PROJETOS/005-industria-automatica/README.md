# 005 — Marca de conteúdo sem aparecer na câmera

Manter uma conta de conteúdo técnico sem aparecer na câmera parece simples até a operação começar: todo dia precisa de ideia, roteiro, vídeo produzido, legenda, capa, publicação no horário, resposta a comentário e análise do que funcionou — e qualquer elo esquecido vira dia sem post ou post publicado com defeito que ninguém conferiu.

Este projeto é o método de operação dessa conta com um agente de IA: engenharia reversa de vídeos de referência para extrair regras de edição, produção diária com QA técnico e editorial, **publicação só após aprovação do pacote exato** (vídeo, capa, legenda e primeiro comentário) e análise do resultado antes do próximo vídeo. Serve para quem quer constância de conteúdo sem aparecer e sem entregar a conta a uma automação que publica sozinha. Meta grande de seguidores ou receita, se existir, é ambição a validar com conteúdo — nunca previsão.

- Categoria: conteúdo / redes sociais
- Dificuldade: alta (produção diária com aprovação e análise)
- Estado: método documentado e reproduzível nesta pasta; métrica inicial pequena é amostra insuficiente para julgar formato, e o método manda declarar isso

## Como usar

1. Baixe [`SKILL.md`](SKILL.md) e coloque na sua IA. Ela traz entrevista de adaptação, passo a passo, portões e modelo do pacote de publicação.
2. Responda à entrevista: tema e posicionamento (o que você domina de verdade e o que não pode afirmar), aparece na câmera ou não, voz própria, narração gerada ou só texto, frequência e horário, quem aprova o pacote, contas de referência e o que copiar é proibido, meta de longo prazo e o que valida antes de escalar.
3. Ajuste [`CONFIG.example.yaml`](CONFIG.example.yaml) com os seus valores, trocando cada `<...>`; horários de produção e publicação são seus, não herdados de ninguém.
4. Use [`PROMPT.md`](PROMPT.md) como pedido inicial e [`WORKFLOW.md`](WORKFLOW.md) para ver o ciclo diário completo.
5. Aprove ou reprove o pacote exato de cada dia. Nada publica antes dessa aprovação, e a publicação é só pelo conector oficial da plataforma ou pelo seu aplicativo — nunca por navegador automatizado com login salvo.
6. Antes do vídeo seguinte, leia a análise do anterior; auditoria semanal e mensal fecha o ciclo com decisões de formato baseadas em evidência.

## Exemplo de uso completo (fictício)

Conta, tema, textos e números abaixo são inventados para mostrar o método; não são dados de nenhuma conta real.

**Entrada.** Uma conta fictícia chamada "Oficina em 30 Segundos" publica vídeo vertical diário sobre manutenção doméstica, sem o dono na câmera, com narração gerada e rótulo de IA. Frequência fictícia: produção às 16:00, publicação às 19:30, após aprovação do dono.

**O que acontece num dia.** A referência analisada é um vídeo fictício de troca de vedação de torneira; a engenharia reversa registra estrutura, ritmo de cortes, gancho, legendas e chamada para comentário, sem copiar roteiro nem identidade. O vídeo do dia é produzido seguindo essas regras e passa pelo QA: 1080x1920, codec H.264 a 12 Mbps, áudio sem corte no meio de frase, legendas em zona segura sem sobreposição, gancho visível no primeiro frame. O pacote exato levado à aprovação é:

- Vídeo: `torneira-vedacao-v3.mp4` (versão 3, após QA)
- Capa: frame do vazamento com o título "Pingando? É a vedação"
- Legenda exata: "Torneira pingando quase sempre é vedação gasta, não cano furado. Troca em minutos, sem chamar encanador. Qual reparo você adia há meses?"
- Primeiro comentário exato: "Se o pinga-pinga volta em uma semana, o problema pode ser a sede da válvula. Querem o vídeo desse caso?"
- Rótulo de IA: sim. QA: aprovado, com teto declarado da narração gerada.

O dono aprova esse pacote e só então a publicação acontece pelo canal oficial. No dia seguinte, a análise registra 42 visualizações e 3 comentários: amostra pequena, declarada insuficiente para concluir que o formato falhou ou funcionou. Comentários comuns são respondidos em ciclo curto; um comentário fictício pedindo orçamento de serviço é escalado para o dono, porque comercial não é respondido pela automação.

**Resultado entregue.** Um vídeo publicado com pacote aprovado e registrado, análise honesta da amostra e nenhuma decisão de formato tomada com número que não sustenta decisão.

## O que tem dentro desta pasta

- [`SKILL.md`](SKILL.md) — a regra completa: posicionamento, engenharia reversa, produção, QA, pacote exato, rota oficial e análise.
- [`WORKFLOW.md`](WORKFLOW.md) — o ciclo diário da referência à análise do dia seguinte.
- [`PROMPT.md`](PROMPT.md) — pedido inicial reproduzível para a sua IA.
- [`CONFIG.example.yaml`](CONFIG.example.yaml) — tema, frequência, horários e rota de publicação comentados.
- [`TEMPLATES/registro.md`](TEMPLATES/registro.md) — modelo do registro de publicação e medição, com exemplo preenchido.
- [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md) — fechamento de cada dia, item a item.
- [`ANALISE/METODOLOGIA.md`](ANALISE/METODOLOGIA.md) — como medir resultado por plataforma sem concluir com amostra pequena.
- [`LIMITACOES.md`](LIMITACOES.md) — limites com caso concreto: amostra pequena, rota errada, suspensão.
- [`TESTES.md`](TESTES.md) — roteiro de testes executável com evidência esperada.
- [`PRIVACIDADE.md`](PRIVACIDADE.md) — o que nunca entra em registro público da operação.

## Como funciona por dentro

O mecanismo é **pacote exato com aprovação antes da rota oficial**. Produção e publicação são separadas por um portão: vídeo, capa, legenda e primeiro comentário são apresentados exatamente como vão ao ar, e a aprovação vale para aquele pacote, não para "o vídeo de hoje" em abstrato. A rota de publicação é só o conector oficial da plataforma ou o aplicativo do dono, porque navegador automatizado com login salvo é o caminho conhecido para suspensão de conta. Antes do portão, QA técnico e editorial confere o verificável; depois dele, a análise do resultado alimenta o próximo roteiro, com amostra pequena declarada insuficiente em vez de virar veredito. Formato aprovado não é revertido sem experimento declarado: mudança de formato é teste com critério, não impulso.

## Limites principais

- **Não promete seguidores, alcance nem receita.** Constância e QA são controláveis; distribuição, não. Caso concreto: vídeo tecnicamente perfeito pode alcançar pouca gente, e o registro declara isso sem culpar o roteiro com amostra de um dígito.
- **Publicar pela rota errada pode suspender a conta.** Navegador automatizado com login salvo está proibido no método; suspensão ou bloqueio para tudo e a retomada é só pela rota oficial.
- **Sem compra de seguidores, engajamento artificial ou mensagem em massa** sem interesse demonstrado.
- **Comercial, reclamação e assunto sensível escalam para o dono.** A automação responde comentário comum; preço, cobrança e promessa são decisão de quem assina a conta.

Detalhe em [`LIMITACOES.md`](LIMITACOES.md).

## Critério de pronto e evidência

Um dia está pronto quando: o pacote exato foi aprovado antes de publicar; a publicação saiu pela rota oficial com rótulo de IA quando o conteúdo é gerado; o link publicado foi relido de volta; a análise do vídeo anterior foi registrada com o tamanho da amostra declarado. A evidência é o registro em [`TEMPLATES/registro.md`](TEMPLATES/registro.md), com pacote, aprovação, link e medição por plataforma.

## Privacidade

Credencial da conta nunca entra em arquivo ou registro; login é pelo cofre ou pelo dono. Dado pessoal de comentarista não é coletado nem republicado. Regras completas em [`PRIVACIDADE.md`](PRIVACIDADE.md).
