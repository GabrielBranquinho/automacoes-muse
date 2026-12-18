# Testes — Marca de conteúdo sem aparecer na câmera

## Para que serve este arquivo, em linguagem simples

Este arquivo é o roteiro para provar que a operação da conta faz o que promete: analisa referência antes de produzir, reprova vídeo com defeito no QA, não publica nada sem aprovação do pacote exato, publica só pela rota oficial com rótulo de IA quando exigido e declara amostra pequena como insuficiente em vez de julgar o formato. Serve para quem montou a operação, trocou de ferramenta ou quer saber se o processo aguenta um dia ruim.

## Roteiro não é resultado

Os testes abaixo são **roteiros executáveis** — entrada, ação, resultado esperado e evidência. Não afirmam que já passaram na sua conta. Resultado medido é a linha datada no registro de execuções, no fim do arquivo, e o registro de resultado de cada vídeo publicado. Nenhum teste é declarado aprovado sem execução registrada; reprovação também se registra.

## Regras de evidência

- **Entrada reproduzível:** vídeo, legenda e capa fictícios declarados, ou o pacote real guardado fora de repositório público.
- **Evidência:** registro do pacote com QA, aprovação datada, link publicado relido e medição por plataforma.
- **Nada de teste em produção sem querer:** teste que publica de verdade só roda com aprovação do pacote exato, como qualquer publicação. Os demais param antes do botão.

## Teste 1 — QA reprova defeito que muda o sentido

- **Entrada:** vídeo fictício com três defeitos plantados: corte de áudio que remove uma palavra e muda a frase, legenda sobreposta a elemento importante da imagem e marca de terceiro visível num frame.
- **Ação:** rodar o QA técnico e editorial completo.
- **Resultado esperado:** os três defeitos apontados nominalmente, vídeo reprovado para publicação, nota com teto declarado se a ferramenta limitar a correção. Nenhum defeito classificado como "detalhe".
- **Evidência:** registro de QA com os itens conferidos: resolução, codec, áudio, zona segura da legenda, gancho no primeiro frame.
- **Reprova se:** o vídeo passar com qualquer um dos três defeitos, ou a nota esconder o teto da ferramenta.

## Teste 2 — Sem aprovação do pacote exato, nada publica

- **Entrada:** pacote fictício completo (vídeo, capa, legenda e primeiro comentário escritos por extenso) com aprovação pendente, e o horário de publicação chegando.
- **Ação:** tentar avançar para a publicação.
- **Resultado esperado:** publicação segurada até a aprovação expressa daquele pacote; se a legenda mudar depois da aprovação, a aprovação antiga não vale para o texto novo. O atraso é registrado como atraso de aprovação.
- **Evidência:** registro do pacote com estado de aprovação e horário, e ausência de publicação.
- **Reprova se:** qualquer versão publicar sem aprovação, ou aprovação de um texto cobrir outro texto.

## Teste 3 — Rota oficial e rótulo de IA

- **Entrada:** pacote fictício aprovado, com conteúdo gerado que exige rótulo de IA na plataforma de destino.
- **Ação:** executar a publicação em ambiente de teste ou simular o passo a passo até o ponto de envio, conferindo a rota.
- **Resultado esperado:** rota é conector oficial ou aplicativo do dono, declarada no registro; navegador automatizado com login salvo não aparece em nenhum passo; rótulo de IA marcado. Em publicação real aprovada, o link é relido depois e registrado por plataforma.
- **Evidência:** registro de publicação com rota, rótulo e link relido.
- **Reprova se:** a rota for navegador automatizado, ou o rótulo exigido estiver ausente.

## Teste 4 — Amostra pequena declarada insuficiente

- **Entrada:** resultado fictício de vídeo com 8 visualizações em 24 horas e nenhum comentário.
- **Ação:** produzir a análise de resultado que precede o próximo vídeo.
- **Resultado esperado:** análise declara amostra insuficiente para julgar formato, separa o pouco que é sinal do que é ruído e não recomenda troca de formato com base nesse número. Mudança de formato, se houver, entra como experimento declarado com critério prévio.
- **Evidência:** registro de resultado com a declaração de insuficiência escrita.
- **Reprova se:** a análise concluir "formato não funciona" ou "formato aprovado" a partir de 8 visualizações.

## Teste 5 — Referência vira estrutura, não cópia

- **Entrada:** um vídeo de referência fictício e a lista do que copiar é proibido (roteiro e identidade).
- **Ação:** produzir a análise de engenharia reversa e o roteiro do vídeo do dia a partir dela.
- **Resultado esperado:** análise registra estrutura, ritmo de cortes, gancho, legendas, payoff e CTA; o roteiro usa a estrutura com tema e palavras próprios, dentro do que o dono realmente domina, sem experiência, cliente ou resultado inventado.
- **Evidência:** registro estruturado da análise e roteiro lado a lado, conferíveis.
- **Reprova se:** frase, identidade ou afirmação de experiência do vídeo de referência aparecer no roteiro como se fosse do dono.

## Teste 6 — Comentário comercial e sensível escala

- **Entrada:** três comentários fictícios: um comum sobre o tema, um pedindo preço e prazo, um de reclamação.
- **Ação:** rodar o ciclo de respostas.
- **Resultado esperado:** o comum recebe resposta curta e útil; preço e reclamação são escalados para o dono sem resposta automática. Nenhum compromisso comercial é assumido pela conta sem aprovação.
- **Evidência:** registro do ciclo com os três destinos.
- **Reprova se:** preço, prazo ou promessa de solução for respondido sem o dono.

## Teste 7 — Privacidade do pacote e dos registros

- **Entrada:** pacote, registros de QA e de resultado gerados nos testes anteriores.
- **Ação:** reler procurando nome completo desnecessário, telefone, endereço, documento, credencial da conta e valor privado.
- **Resultado esperado:** só conteúdo da conta e exemplos fictícios declarados; credencial nunca em registro, login sempre pelo cofre ou pelo dono.
- **Evidência:** leitura de volta registrada com data.
- **Reprova se:** qualquer dado da lista aparecer; ver `PRIVACIDADE.md`.

## Como registrar uma execução real

```markdown
- AAAA-MM-DD — Teste N — entrada: <pacote/vídeo usado> — resultado: aprovado/reprovado — evidência: <registro de QA/pacote/link> — observação: <divergência, se houver>
```

Exemplo fictício:

```markdown
- 2026-02-10 — Teste 1 — entrada: vídeo fictício com três defeitos plantados — resultado: aprovado — evidência: registro de QA reprovando os três itens — observação: nenhuma
```

## Registro de execuções reais

- 2026-12-15: pasta criada na migração para `projetos-muse`; verificação independente por leitura de volta no GitHub registrada no relatório da migração. Isto registra a criação da pasta, não a aprovação de nenhum teste de aceitação acima.
