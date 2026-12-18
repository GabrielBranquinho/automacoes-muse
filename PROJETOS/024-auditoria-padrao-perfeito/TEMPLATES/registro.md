# TEMPLATES/registro.md — Registro de diagnóstico, fila, lotes, vereditos e medição

Este arquivo é o modelo do registro externo da auditoria: o artefato legível onde vivem o diagnóstico com denominador, a fila dividida em lotes, o estado de cada lote, os vereditos arquivo a arquivo, as correções, as exceções aguardando decisão e a medição agregada. Ele serve para o estado da elevação nunca morar na memória de quem coordena: qualquer pessoa ou agente lê o registro e sabe quantos arquivos a coleção tem, quantos já foram aprovados, qual lote está aberto, o que foi reprovado e por quê, e o que aguarda decisão do dono. Sem este registro atualizado no mesmo ciclo de cada mudança, "está quase tudo elevado" é impressão, não estado. A skill autossuficiente está em [`../SKILL.md`](../SKILL.md); o fluxo completo, em [`../WORKFLOW.md`](../WORKFLOW.md).

## O que registrar

Registre, no mesmo ciclo em que acontece: o diagnóstico (contagem da coleção inteira na fonte, resultado da amostra representativa e limite da amostragem com o não lido em número); a fila externa completa, com cada lote nomeando projeto ou item, arquivos e critério, e a conta dos lotes fechando o denominador; a abertura e a publicação de cada lote, com leitura de volta conferida; o resultado da CI ou do validador de cada lote que toca o caminho vigiado, ou a pendência nomeada com a publicação exata a conferir; o veredito do verificador independente arquivo a arquivo, com defeito concreto nomeado em cada reprovação; a correção só dos reprovados e a nova verificação só dos corrigidos; o fechamento de cada lote com fila, contagens recalculadas da fonte e vitrines atualizadas; candidato novo aprovado, registrado na fila para já nascer no padrão perfeito; exceção permanente encontrada, com proposta exata e estado da decisão do dono; e a medição agregada com denominador a cada lote fechado.

Não registre dado pessoal nem operação privada em registro público: fila real, vereditos reais e contagens reais da sua coleção ficam no seu ambiente quando a coleção é sua; o modelo público traz só placeholders e exemplo fictício declarado. Credencial nunca entra no registro. Número sem fonte conferida não entra como fato: entra como "não conferido", nomeado, até alguém conferir na fonte.

## Modelo de linha de ocorrência

Cada ocorrência do registro é uma linha datada, nesta forma:

```text
<data> · <tipo> · <lote ou item> · <o que aconteceu, com números e denominador> · <evidência: onde conferir> · <estado depois>
```

Tipos de ocorrência: `diagnostico`, `fila`, `lote-publicado`, `leitura-de-volta`, `ci`, `veredito`, `correcao`, `nova-verificacao`, `lote-fechado`, `candidato-novo`, `excecao-proposta`, `decisao-dono`, `medicao`. Uma linha por fato: publicação, leitura de volta, CI e veredito são fatos diferentes e ganham linhas diferentes, para nenhum "pronto" esconder qual conferência ainda falta.

## Definição dos campos

- **Data:** o dia em que o fato aconteceu, no formato ano-mês-dia. Linha sem data não entra: auditoria sem data vira narrativa, e narrativa não se confere.
- **Tipo:** um dos tipos acima. Tipo novo só entra se nenhum existente descreve o fato, e passa a valer para o registro inteiro a partir daí.
- **Lote ou item:** o lote afetado e, quando o fato é de arquivo, o projeto e o arquivo nomeados. Veredito sem arquivo nomeado não é veredito, é impressão.
- **O que aconteceu:** o fato com números e denominador explícitos — aprovados e reprovados somando o total do lote, aprovados acumulados sobre o total da coleção, contagem recalculada da fonte. Percentual sem denominador não entra.
- **Evidência:** onde conferir o fato — publicação exata, execução da CI lida, leitura de volta conferida arquivo a arquivo, contagem da fonte. "Conferido" sem dizer onde não é evidência.
- **Estado depois:** como a fila fica após a ocorrência — lote aguardando verificação, reprovados em correção, lote fechado, exceção aguardando decisão. É este campo que impede lote parado sem aviso: estado que não muda também é estado, e fica visível.

Regra de fechamento que o registro precisa sustentar: um lote só aparece como fechado quando aprovados anteriores mais corrigidos aprovados em nova verificação somam o total do lote, com as linhas de veredito e de nova verificação presentes. A auditoria só aparece como encerrada quando os aprovados acumulados somam o denominador inteiro da coleção e cada exceção tem linha de decisão do dono ou de proposta nomeada aguardando.

## Exemplo preenchido (fictício)

Registro fictício da auditoria da biblioteca de 8 guias de cozinha comunitária de uma associação inventada, 8 arquivos por guia, denominador de 64 arquivos nas pastas e 4 vitrines. Associação, guias, datas e números são fictícios; copia-se o formato, não os valores:

```text
2026-02-02 · diagnostico · coleção inteira · script contou na fonte 64 arquivos e 18.240 palavras (média de 285 por arquivo); 41 arquivos abaixo de 400 palavras e 23 com 400 ou mais (41 + 23 = 64); 27 placeholders em 19 arquivos; 6 links internos quebrados; 1 arquivo falhou na leitura por codificação, registrado como novidade e lido manualmente (63 lidos pelo script + 1 falha = 64) · evidência: saída do script de contagem e leitura manual anotada · estado: diagnóstico aberto, amostra a ler
2026-02-02 · diagnostico · amostra representativa · 16 arquivos lidos por inteiro (guia principal e limites de cada um dos 8 guias): 5 fortes e 11 rasos (5 + 11 = 16); limite declarado: 48 arquivos fora da amostra (64 − 16 = 48) continuam não provados, amostragem não é leitura letra por letra · evidência: anotações de leitura dos 16 · estado: diagnóstico pronto, fila a montar
2026-02-02 · excecao-proposta · pasta legada · pasta de receitas antigas com 14 arquivos fora do denominador de 64; proposta exata à coordenadora: manter fora da auditoria até decisão sobre migrar, arquivar ou apagar, sem mexer por autonomia · evidência: contagem da pasta na fonte · estado: aguardando decisão da coordenadora
2026-02-03 · fila · lotes A–D · fila externa criada por guia, arquivo e critério, em 4 lotes por tipo: A registros (8), B limites, testes e privacidade (24), C guia principal e README (16), D configuração e checklist (16); 8 + 24 + 16 + 16 = 64, cada arquivo em exatamente um lote; um lote por vez no repositório da biblioteca · evidência: arquivo de fila no espaço interno · estado: nenhum lote aberto
2026-02-09 · lote-publicado · lote A · 8 registros reescritos após leitura inteira de cada um e publicados · evidência: publicação do lote no repositório · estado: aguardando leitura de volta, CI e veredito
2026-02-09 · leitura-de-volta · lote A · 8 de 8 registros publicados idênticos ao preparado, conferidos arquivo a arquivo · evidência: comparação do publicado com o preparado · estado: aguardando CI e veredito
2026-02-09 · ci · lote A · CI do caminho vigiado vermelha por link interno quebrado; processo pausado, nenhum outro lote aberto · evidência: execução da CI da publicação do lote A, lida no mesmo dia · estado: correção do link pendente
2026-02-10 · correcao · lote A · link interno corrigido e republicado, com leitura de volta do arquivo corrigido · evidência: publicação da correção · estado: aguardando conferência da CI
2026-02-10 · ci · lote A · CI verde conferida na execução da publicação da correção · evidência: execução da CI lida · estado: aguardando veredito do verificador independente
2026-02-11 · veredito · lote A · verificador independente leu os 8 registros publicados: 5 aprovados e 3 reprovados (5 + 3 = 8); defeitos nomeados: exemplo com placeholder, número que não fecha, instrução para seção inexistente, um de cada tipo · evidência: leitura integral do publicado por quem não executou o lote · estado: correção só dos 3 reprovados pendente
2026-02-13 · correcao · lote A · só os 3 registros reprovados corrigidos nos pontos nomeados e publicados, com leitura de volta dos 3 idênticos ao preparado · evidência: publicação da correção e comparação arquivo a arquivo · estado: aguardando CI e nova verificação
2026-02-13 · ci · lote A · CI verde conferida na execução da publicação da correção · evidência: execução da CI lida · estado: aguardando nova verificação
2026-02-16 · nova-verificacao · lote A · verificador independente aprovou os 3 corrigidos, 3 de 3, sem reabrir os 5 aprovados anteriores · evidência: leitura integral dos 3 corrigidos publicados · estado: lote A pronto para fechar
2026-02-16 · lote-fechado · lote A · 5 aprovados anteriores + 3 corrigidos aprovados = 8 de 8; fila atualizada e contagens recalculadas da fonte no mesmo ciclo: 8 aprovados de 64 · evidência: linhas de veredito e nova verificação acima · estado: lote B liberado
2026-02-20 · candidato-novo · guia de caldos e fundos · candidato aprovado pela coordenadora durante o lote B; registrado na fila depois do lote D para já nascer no padrão perfeito com os 8 arquivos completos, sem furar o lote corrente; contagens só mudam na criação, de 8 para 9 guias e de 64 para 72 arquivos, recalculadas da fonte no ciclo da criação · evidência: decisão registrada na fila · estado: aguardando a vez na fila
2026-02-23 · lote-publicado · lote B · 24 arquivos de limites, testes e privacidade reescritos após leitura inteira e publicados, com leitura de volta de 24 de 24 idênticos ao preparado · evidência: publicação do lote e comparação arquivo a arquivo · estado: aguardando CI e veredito
2026-02-23 · ci · lote B · CI verde conferida na execução da publicação do lote B · evidência: execução da CI lida · estado: aguardando veredito
2026-02-24 · veredito · lote B · verificador independente aprovou 24 de 24, nenhuma reprovação · evidência: leitura integral dos 24 publicados por quem não executou o lote · estado: lote B pronto para fechar
2026-02-24 · lote-fechado · lote B · 24 de 24 aprovados; fila, contagens recalculadas da fonte e painel atualizados no mesmo ciclo: 32 aprovados de 64 (8 do lote A + 24 do lote B) · evidência: linha de veredito acima e painel conferido · estado: lote C liberado
2026-03-09 · lote-publicado · lote C · 16 arquivos de guia principal e README reescritos após leitura inteira e publicados, com leitura de volta de 16 de 16 idênticos ao preparado · evidência: publicação do lote e comparação arquivo a arquivo · estado: aguardando verificação independente e conferência da CI, ainda não declarado pronto
2026-03-10 · medicao · coleção inteira · aprovados 32 de 64, metade da coleção; aguardando verificação e CI 16 (lote C); não abertos 16 (lote D); 32 + 16 + 16 = 64; lotes fechados 2 de 4; reprovações 3, uma de cada tipo; CI vermelha 1 vez, com pausa e correção; candidato novo 1 na fila; exceção da pasta legada aguardando decisão · evidência: linhas acima e contagem da fonte · estado: lote C aguardando, lote D não aberto
```

Repare no que o exemplo sustenta: cada número aparece com denominador e fecha com os vizinhos — amostra de 16 com 48 fora somando os 64, lotes somando 64, veredito do lote A somando 8, fechamento somando aprovados anteriores e corrigidos, medição somando aprovados, aguardando e não abertos. Linha que não fecha com as outras é defeito do registro, e o verificador do próximo lote tem onde apontar.

## Regras do registro

- **Atualização no mesmo ciclo, por quem executa.** Publicou, relê e registra; veredito saiu, registra; lote fechou, fila, contagens e vitrines mudam no mesmo ciclo, antes de declarar pronto. Registro atualizado "depois" é estado velho com data nova.
- **Um fato por linha, com evidência nomeada.** Publicação, leitura de volta, CI, veredito, correção e fechamento são linhas separadas; nenhuma linha declara pronto escondendo conferência que ainda falta.
- **Denominador sempre.** Aprovado sem total, percentual sem base e contagem copiada da anterior somada de cabeça não entram; contagem se recalcula da fonte a cada lote que a muda.
- **Reprovação com defeito concreto e tipo.** "Não gostei" não é veredito; defeito nomeado por arquivo é. O tipo registrado alimenta a conferência mecânica dos lotes seguintes.
- **Exceção visível até decidir.** Gasto, comercial, sensível, histórico e pasta legada aguardam decisão nomeados na fila, com proposta exata; item excepcional nunca some do registro para a conta fechar bonita.
- **Histórico não se reescreve.** Linha errada se corrige com linha nova datada referenciando a antiga; apagar ou editar linha passada destrói a evidência que o registro existe para guardar.
- **Fronteira de privacidade.** Registro real da sua operação fica no seu ambiente; modelo público só com placeholders e exemplo fictício declarado, sem dado pessoal, sem biografia disfarçada e sem credencial. Detalhe em [`../PRIVACIDADE.md`](../PRIVACIDADE.md).
