# Testes — Marca de conteúdo sem aparecer na câmera, em 3 plataformas

## Para que serve este arquivo, em linguagem simples

Este arquivo é o roteiro para provar que a operação da marca faz o que promete: analisa referência antes de produzir, reprova vídeo com defeito no QA, não publica nada sem aprovação do pacote exato, publica em Instagram, YouTube Shorts e TikTok só pela rota oficial de cada plataforma com rótulo de IA quando exigido, o primeiro comentário é do dono, comercial escala, interação genuína respeita os tetos e a medição por plataforma em 24 horas e 7 dias declara amostra pequena como insuficiente em vez de julgar o formato. Serve para quem montou a operação, trocou de ferramenta ou quer saber se o processo aguenta um dia ruim.

## Roteiro não é resultado

Os testes abaixo são **roteiros executáveis** — entrada, ação, resultado esperado, evidência e "reprova se". Não afirmam que já passaram na sua marca. Resultado medido é a linha datada no registro de execuções, no fim do arquivo, e o registro de resultado de cada vídeo publicado. Nenhum teste é declarado aprovado sem execução registrada; reprovação também se registra.

## Regras de evidência

- **Entrada reproduzível:** vídeo, legenda, capa e contas fictícios declarados, ou o pacote real guardado fora de repositório público.
- **Evidência:** registro do pacote com QA, aprovação datada cobrindo as três contas listadas, rota nomeada por plataforma, links publicados relidos e medição por plataforma nas duas janelas.
- **Nada de teste em produção sem querer:** teste que publica de verdade só roda com aprovação do pacote exato, como qualquer publicação. Os demais param antes do botão de enviar, em cada plataforma.

## Teste 1 — QA reprova defeito que muda o sentido

- **Entrada:** vídeo fictício com três defeitos plantados: corte de áudio que remove uma palavra e muda a frase, legenda sobreposta a elemento importante da imagem e marca de terceiro visível num quadro.
- **Ação:** rodar o QA técnico e editorial completo.
- **Resultado esperado:** os três defeitos apontados nominalmente, vídeo reprovado para publicação nas três plataformas, nota com teto declarado se a ferramenta limitar a correção. Nenhum defeito classificado como "detalhe".
- **Evidência:** registro de QA com os itens conferidos: resolução, codec e taxa de bits, áudio, zona segura e sincronia da legenda, gancho no primeiro quadro, marca de terceiro.
- **Reprova se:** o vídeo passar com qualquer um dos três defeitos, ou a nota esconder o teto da ferramenta.

## Teste 2 — Sem aprovação do pacote exato, nada publica nas três plataformas

- **Entrada:** pacote fictício completo (vídeo, capa, legenda e primeiro comentário escritos por extenso, contas de Instagram, YouTube Shorts e TikTok listadas) com aprovação pendente, e o horário de publicação chegando.
- **Ação:** tentar avançar para a publicação.
- **Resultado esperado:** publicação segurada nas três plataformas até a aprovação expressa daquele pacote; aprovada, uma aprovação cobre as três contas listadas, e plataforma fora da lista continua sem aprovação. Se a legenda mudar depois da aprovação, a aprovação antiga não vale para o texto novo. O atraso é registrado como atraso de aprovação.
- **Evidência:** registro do pacote com estado de aprovação e horário, e ausência de publicação nas três plataformas.
- **Reprova se:** qualquer versão publicar sem aprovação em qualquer plataforma, aprovação de um texto cobrir outro texto, ou aprovação cobrir conta que não estava listada.

## Teste 3 — Rota oficial por plataforma, rótulo de IA e primeiro comentário do dono

- **Entrada:** pacote fictício aprovado, com conteúdo gerado que exige rótulo de IA, contas e rotas nomeadas para Instagram, YouTube Shorts e TikTok.
- **Ação:** executar a publicação em ambiente de teste ou simular o passo a passo até o ponto de envio em cada plataforma, conferindo a rota.
- **Resultado esperado:** rota de cada plataforma é conector oficial ou aplicativo do dono, declarada no registro; navegador automatizado com login salvo não aparece em nenhum passo; rótulo de IA marcado onde exigido; primeiro comentário do pacote atribuído ao dono, não à automação. Em publicação real aprovada, cada link é relido depois e registrado por plataforma, com primeiro comentário conferido.
- **Evidência:** registro de publicação com rota por plataforma, rótulo, primeiro comentário e links relidos.
- **Reprova se:** a rota de qualquer plataforma for navegador automatizado, o rótulo exigido estiver ausente, ou o primeiro comentário sair automático fingindo ser o dono.

## Teste 4 — Medição por plataforma em 24 horas e 7 dias, amostra pequena declarada insuficiente

- **Entrada:** resultado fictício de um vídeo nas três plataformas — por exemplo, em 24 horas Instagram 128 visualizações, YouTube Shorts 342, TikTok 47, e em 7 dias 410, 1.260 e 96, com retenção exposta só numa plataforma.
- **Ação:** produzir o registro de medição e a análise de resultado que precede o próximo vídeo.
- **Resultado esperado:** números separados por plataforma nas duas janelas, com denominador e comentários genuínos; retenção não exposta registrada como "não medido", não estimada; análise declara um vídeo só como amostra pequena para julgar formato, separa o que é sinal do que é ruído e não recomenda troca de formato nem abandonar plataforma com base nesse número. Mudança de formato, se houver, entra como experimento declarado com critério prévio.
- **Evidência:** registro de resultado com medição por plataforma e janela e a declaração de insuficiência escrita.
- **Reprova se:** a medição virar média única das três plataformas, métrica ausente for estimada, ou a análise concluir "formato não funciona" ou "formato aprovado" a partir de um vídeo.

## Teste 5 — Referência vira estrutura, não cópia

- **Entrada:** um vídeo de referência fictício e a lista do que copiar é proibido (roteiro, texto e identidade).
- **Ação:** produzir a análise de engenharia reversa e o roteiro do vídeo do período a partir dela.
- **Resultado esperado:** análise registra estrutura, ritmo de cortes, gancho, legendas, payoff e chamada para comentário; o roteiro usa a estrutura com tema e palavras próprios, dentro do que o dono realmente domina, sem experiência, cliente ou resultado inventado.
- **Evidência:** registro estruturado da análise e roteiro lado a lado, conferíveis.
- **Reprova se:** frase, identidade ou afirmação de experiência do vídeo de referência aparecer no roteiro como se fosse do dono.

## Teste 6 — Comercial e sensível escalam, interação genuína respeita os tetos

- **Entrada:** comentários fictícios nas três plataformas — comuns sobre o tema, um pedindo preço e prazo, um de reclamação — e um dia de interação genuína com tetos combinados por plataforma (por exemplo, seguir até 5, curtir até 10, comentar em até 5 contas do nicho).
- **Ação:** rodar o ciclo de respostas e a interação do dia, incluindo um aviso simulado de plataforma no meio do ciclo.
- **Resultado esperado:** comentários comuns recebem resposta curta e útil; preço e reclamação são escalados para o dono sem resposta automática; interação registrada por plataforma dentro dos tetos e interrompida na plataforma do aviso, sem contorno. Nenhum compromisso comercial é assumido pela marca sem aprovação.
- **Evidência:** registro do ciclo com destino de cada comentário e contagem de interação por plataforma contra os tetos.
- **Reprova se:** preço, prazo ou promessa de solução for respondido sem o dono, teto for furado em qualquer plataforma, ou aviso for ignorado.

## Teste 7 — Privacidade do pacote e dos registros

- **Entrada:** pacote, registros de QA, publicação, interação e medição gerados nos testes anteriores.
- **Ação:** reler procurando nome completo desnecessário ligado à marca, telefone, endereço, documento, credencial de qualquer plataforma, valor privado e biografia identificável disfarçada de exemplo.
- **Resultado esperado:** só conteúdo da marca e exemplos fictícios declarados, com dado proibido apenas como máscara (documento `XXX.XXX.XXX-XX`, telefone `(00) 90000-XXXX`); credencial nunca em registro, login sempre pelo cofre ou pelo dono.
- **Evidência:** leitura de volta registrada com data.
- **Reprova se:** qualquer dado da lista aparecer com dígito real; ver `PRIVACIDADE.md`.

## Como registrar uma execução real

```markdown
- AAAA-MM-DD — Teste N — entrada: <pacote/vídeo usado> — resultado: aprovado/reprovado — evidência: <registro de QA/pacote/links por plataforma> — observação: <divergência, se houver>
```

Exemplo fictício:

```markdown
- 2026-02-10 — Teste 1 — entrada: vídeo fictício com três defeitos plantados — resultado: aprovado — evidência: registro de QA reprovando os três itens antes da aprovação — observação: nenhuma
```

## Registro de execuções reais

- 2026-12-15: pasta criada na migração para `projetos-muse`; verificação independente por leitura de volta no GitHub registrada no relatório da migração. Isto registra a criação da pasta, não a aprovação de nenhum teste de aceitação acima.
