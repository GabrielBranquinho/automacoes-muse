# Registro do pacote de publicação — modelo

Este arquivo é um **modelo para copiar e preencher** a cada vídeo produzido para uma conta de conteúdo sem o dono aparecer na câmera. Ele serve para qualquer pessoa, em qualquer tema: troque os espaços entre `< >` pelos seus valores e apague o que não se aplicar. Genérico aqui significa **adaptável**, nunca raso: o modelo já vem com a explicação do que cada campo significa, o porquê técnico de ele existir e um exemplo preenchido no fim.

## Para que serve este registro, em linguagem simples

Publicar vídeo todo dia sem aparecer na câmera é uma operação: analisar referência, produzir, conferir qualidade, montar legenda e capa, publicar e medir. O erro mais caro dessa operação é publicar a versão errada — vídeo sem a correção, legenda de ontem, capa trocada — ou publicar sem o dono ter visto exatamente o que vai ao ar.

Este registro é o **pacote exato de publicação**: os arquivos e textos, na versão final, que o dono aprova antes de qualquer coisa ir ao ar. Nada publica antes da aprovação expressa deste pacote. Depois de publicado, o mesmo registro guarda onde foi publicado, quando, e o resultado medido — porque o próximo vídeo só é produzido depois de analisar o anterior, e essa análise precisa de dado, não de memória.

## Como preencher, campo a campo

Copie o bloco abaixo para cada vídeo. Cada campo tem a explicação em linguagem simples e, onde importa, o detalhe técnico.

```markdown
# Pacote de publicação — <DATA> — <TEMA DO VÍDEO>

## O pacote exato (o que o dono aprova)
- Vídeo: <arquivo e versão, ex.: video-2026-01-15-v3.mp4>
- Capa: <arquivo da capa>
- Legenda: <texto exato, copiado como vai ao ar>
- Primeiro comentário: <texto exato>
- Rótulo de IA: <sim/não — sim quando o conteúdo é gerado>
- Plataformas: <conta exata em cada plataforma>

## QA antes da aprovação
- QA técnico: <resolução, codec, áudio conferidos>
- QA editorial: <legendas em zona segura, sem sobreposição, gancho no primeiro frame>
- Nota de qualidade e teto declarado: <nota; teto da ferramenta, se houver>

## Aprovação e publicação
- Aprovação do dono: <pendente / aprovado em AAAA-MM-DD HH:MM>
- Rota de publicação: <conector oficial da plataforma ou aplicativo do dono>
- Publicado em: <data/hora e link em cada plataforma, ou "não publicado">

## Resultado medido (antes do próximo vídeo)
- Medição 24 h: <visualizações, retenção se disponível, por plataforma>
- Medição 7 dias: <idem>
- Leitura honesta: <o que o dado permite concluir; amostra pequena = insuficiente>
```

- **Vídeo (arquivo/versão)**: o nome exato do arquivo final, com versão. "O vídeo de hoje" não identifica nada quando existem v1, v2 e v3 na pasta; a versão aprovada é a versão publicada, e o registro prova qual foi.
- **Capa, legenda, primeiro comentário**: os textos exatos, copiados como vão ao ar — não um resumo deles. Aprovar resumo e publicar texto diferente é aprovar outra coisa.
- **Rótulo de IA**: sim quando o conteúdo é gerado. É regra da plataforma e de honestidade com quem assiste; o campo existe para a decisão ser explícita, não esquecida.
- **Plataformas**: a conta exata em cada plataforma do cross-post. Uma aprovação cobre o pacote nas plataformas listadas; plataforma fora da lista não está aprovada.
- **QA técnico e editorial**: a conferência antes da entrega — resolução, codec, áudio; legendas em zona segura, sem sobreposição, gancho no primeiro frame. **Nota com teto declarado**: se a ferramenta limita a qualidade (por exemplo, narração gerada com teto conhecido), o teto é escrito ao lado da nota, em vez de inflar a nota para parecer que o limite não existe.
- **Aprovação do dono**: pendente ou aprovado com data/hora. Sem aprovação registrada, o pacote não publica — mesmo que o horário de publicação chegue.
- **Rota de publicação**: somente o conector oficial da plataforma ou o aplicativo do dono. Nunca navegador automatizado com login salvo: essa rota já causou suspensão de conta neste tipo de operação, e suspensão registrada aqui vira parada, não contorno.
- **Publicado em**: data/hora e link por plataforma, conferidos por leitura de volta depois de publicar. Publicação que não foi relida é impressão de que foi ao ar.
- **Resultado medido**: números por plataforma em 24 horas e 7 dias, quando disponíveis. A leitura é honesta sobre o tamanho da amostra: meia dúzia de visualizações não prova que o formato falhou nem que funcionou — declara-se amostra insuficiente e segue-se medindo.

## O mecanismo por trás do registro (técnico)

O pacote funciona como **contrato de versão**: aprovação, publicação e medição apontam para o mesmo arquivo e os mesmos textos. Isso separa três defeitos que sem registro se confundem: vídeo ruim (QA reprovou ou aprovou mal), publicação errada (versão diferente da aprovada) e distribuição fraca (pacote certo, alcance baixo). Cada um tem correção diferente, e só o registro permite dizer qual aconteceu. A análise de referência que alimenta a produção (estrutura, ritmo de cortes, gancho, legendas, payoff e CTA, em registro estruturado) fica no projeto de engenharia reversa de vídeo; aqui entra só o que foi aplicado neste vídeo, via QA e nota. Mudança de formato é experimento declarado, com critério: formato aprovado não é revertido em silêncio no vídeo seguinte.

## Limites, com caso concreto

- O registro não promete seguidores, alcance nem receita. Meta grande é ambição a validar com conteúdo, não previsão — e o campo de resultado existe justamente para a validação ser por dado.
- Caso concreto de limite de leitura: vídeo com 8 visualizações em 24 horas não diz nada sobre o roteiro; o gargalo pode ser distribuição da conta nova. Concluir "formato ruim" e trocar tudo desperdiça o experimento; o registro manda declarar amostra insuficiente.
- Comentário comercial, reclamação e assunto sensível escalam para o dono; a resposta automática cobre só comentário comum, curto e útil. Sem compra de seguidores, engajamento artificial ou mensagem em massa.
- Suspensão ou bloqueio da conta: parar, registrar neste arquivo o que aconteceu e só retomar pela rota oficial.

## Exemplo preenchido

Pacote fictício completo, com contas, textos e links de exemplo, para mostrar o nível de detalhe esperado — nenhum dado abaixo é de uma conta real. Repare que no pacote aprovado não sobra placeholder: legenda e primeiro comentário estão escritos por extenso, cada plataforma tem a conta exata e a rota exata, e cada link publicado está registrado.

```markdown
# Pacote de publicação — 2026-01-15 — por que a máquina para sem aviso

## O pacote exato (o que o dono aprova)
- Vídeo: video-2026-01-15-v3.mp4
- Capa: capa-2026-01-15.png
- Legenda: "A máquina não parou do nada. Ela avisou três vezes — no ruído, na vibração e na temperatura — e ninguém registrou. Parada sem aviso quase sempre é aviso sem registro. Você já viu isso acontecer no seu turno?"
- Primeiro comentário: "Quem trabalha no chão de fábrica: qual foi o aviso mais ignorado que você já viu virar parada? Conta aqui embaixo."
- Rótulo de IA: sim
- Plataformas: Instagram @fabrica.explicada.exemplo; YouTube @FabricaExplicadaExemplo; TikTok @fabrica.explicada.exemplo (contas fictícias deste exemplo)

## QA antes da aprovação
- QA técnico: 1080x1920, codec e áudio conferidos, sem corte no meio de frase
- QA editorial: legendas em zona segura, sem sobreposição, gancho no primeiro frame
- Nota de qualidade e teto declarado: 8/10; teto: narração gerada, ritmo limitado pela ferramenta

## Aprovação e publicação
- Aprovação do dono: aprovado em 2026-01-15 18:20, cobrindo vídeo v3, capa, legenda e primeiro comentário acima, nas três contas listadas
- Rota de publicação: Instagram pelo conector oficial da plataforma; YouTube pelo aplicativo do dono; TikTok pelo aplicativo do dono
- Publicado em: 2026-01-15 19:00 — Instagram: https://exemplo.invalid/instagram/video-2026-01-15; YouTube: https://exemplo.invalid/youtube/video-2026-01-15; TikTok: https://exemplo.invalid/tiktok/video-2026-01-15 (links fictícios; os três relidos de volta após publicar)

## Resultado medido (antes do próximo vídeo)
- Medição 24 h: Instagram: 42 visualizações; YouTube: 17; TikTok: 9 (números ilustrativos)
- Medição 7 dias: a medir em 2026-01-22
- Leitura honesta: amostra pequena; insuficiente para julgar o formato. Gargalo provável: distribuição.
```

## Regras deste registro

- **Nada publica sem aprovação do pacote exato** — vídeo, legenda, capa e conta. Aprovou uma versão, publica aquela versão.
- **Número só medido.** Visualização, retenção e seguidores vêm da plataforma, por plataforma, com data. Sem medição, escreva "não medido".
- **Experiência e resultado não se inventam.** O posicionamento da conta parte do que o dono realmente domina; cliente, caso e resultado fictícios não entram em roteiro nem neste registro.
- **Evidência de conclusão:** link de cada plataforma relido depois de publicar e registrado neste pacote. Publicação sem leitura de volta não é declarada no ar.
- **Falha também registra.** Publicação que não foi ao ar, conta suspensa e QA reprovado entram com o motivo exato — é esse dado que corrige a operação.
