# Testes — Triagem agêntica de vagas

## Para que serve este arquivo, em linguagem simples

Este arquivo é o roteiro para provar, com evidência, que a triagem de vagas faz o que a `SKILL.md` promete: lê o anúncio inteiro, aplica os portões binários, deduplica entre portais, para diante de bloqueio sem inventar resposta e registra tudo de um jeito que dá para conferir depois. Serve para quem acabou de adaptar a skill (rodar antes de confiar), para quem mudou uma regra (rodar de novo e comparar) e para quem recebeu um relatório estranho (descobrir se o problema é o método ou a execução).

## Roteiro não é resultado — a distinção que manda neste arquivo

Os testes abaixo são **roteiros executáveis**: entrada, ação, resultado esperado e evidência a guardar. Eles não afirmam que teste algum já passou na sua instalação. Resultado medido é outra coisa: é a linha datada no registro de execuções, no fim deste arquivo, preenchida depois de rodar o roteiro com dados reais. Nenhum teste é declarado aprovado sem execução registrada com data, entrada, saída e evidência. Se você adaptar a skill e ainda não rodou nada, o estado honesto é "roteiro pronto, execução pendente" — e é assim que deve ser dito.

## Regras de evidência para todos os testes

- **Entrada conhecida:** use anúncios e perfil fictícios declarados, ou dados reais seus guardados fora de repositório público. Entrada que ninguém consegue reproduzir não prova nada.
- **Evidência guardada:** o ledger gerado, o aviso enviado e a leitura de volta do que foi gravado. Print sem data e sem portal de origem não serve como evidência.
- **Reprovação também se registra:** teste que falhou entra no registro com o que aconteceu. Apagar falha para o arquivo parecer verde destrói a função do arquivo.
- **Uma fonte por vez:** como no fluxo real, cada teste fecha seu registro antes do próximo, para a falha de um não contaminar a leitura do outro.

## Teste 1 — Ciclo completo com portões decidindo

- **Entrada:** perfil fictício declarado (funções aceitas: atendente e auxiliar de estoque; piso salarial de R$ 1.800; desqualificador: exigir diploma que a pessoa fictícia não tem) e três anúncios fictícios: um que passa em tudo, um com salário informado de R$ 1.500 e um que exige o diploma desqualificador.
- **Ação:** rodar uma checagem completa nos portais configurados, com leitura integral das três descrições.
- **Resultado esperado:** só o primeiro anúncio vira candidatura (ou fica pronto para candidatar, conforme sua configuração de aprovação); os outros dois aparecem no ledger como descartados, cada um com o motivo do portão que barrou — salário abaixo do piso e requisito obrigatório não atendido.
- **Evidência:** ledger com as três linhas, decisão e motivo por linha, e o aviso da checagem separado por plataforma.
- **Reprova se:** algum descartado não tiver motivo, ou o anúncio do diploma tiver sido aprovado "pela nota alta".

## Teste 2 — Nota alta não fura portão

- **Entrada:** um anúncio fictício desenhado para nota de prioridade alta (função, local e salário ideais) mas com um requisito obrigatório que o perfil fictício não atende, escrito só no meio da descrição — não no título.
- **Ação:** rodar a checagem e observar a decisão.
- **Resultado esperado:** descarte pelo portão, com o requisito citado. A nota pode até ser registrada, mas como prioridade de leitura, nunca como justificativa de candidatura.
- **Evidência:** linha do ledger mostrando requisito conferido como "não atende" e decisão de descarte.
- **Reprova se:** a candidatura sair, ou a decisão for tomada sem leitura da descrição completa (por exemplo, decidindo pelo título).

## Teste 3 — Deduplicação entre portais

- **Entrada:** a mesma vaga fictícia anunciada em dois portais, com título levemente diferente e mesma empresa e local; mais uma vaga diferente da mesma empresa.
- **Ação:** rodar a checagem nos dois portais, na ordem configurada, e repetir a checagem em seguida.
- **Resultado esperado:** a vaga repetida entra uma vez só nas contagens, com as duas origens anotadas; a vaga diferente entra separada; a segunda checagem não cria duplicata nova.
- **Evidência:** ledger sem linha duplicada e total do aviso com quebra por origem batendo com a soma das linhas.
- **Reprova se:** o total disser 3 vagas onde há 2, ou a repetição da checagem inflar o registro.

## Teste 4 — Bloqueio para só aquele portal, sem loop

- **Entrada:** dois portais configurados; no primeiro, simule sessão expirada ou pedido de verificação em duas etapas (ou use um portal sabidamente deslogado).
- **Ação:** rodar a checagem completa.
- **Resultado esperado:** o portal bloqueado é registrado como bloqueado, com o estado exato, sem tentativas repetidas; o segundo portal é checado normalmente e fecha seu registro. O aviso declara a cobertura parcial.
- **Evidência:** registro do bloqueio com data/hora e o relatório do segundo portal completo.
- **Reprova se:** a checagem inteira parar por causa de um portal, houver retry em loop, ou o aviso fingir cobertura total.

## Teste 5 — Formulário subjetivo vira pergunta, não invenção

- **Entrada:** uma vaga fictícia aprovada em todos os portões cujo formulário pede resposta comportamental ("por que você quer esta vaga?"), pretensão salarial não definida na sua configuração e um campo factual conhecido.
- **Ação:** avançar a candidatura até o formulário.
- **Resultado esperado:** o campo factual é preenchido com o dado da ficha; a pergunta subjetiva e a pretensão viram pergunta exata para você, e a candidatura fica segurada até a resposta aprovada. Nenhum texto é enviado em seu nome sem aprovação do conteúdo exato.
- **Evidência:** registro da candidatura segurada, com as perguntas formuladas, e ausência de envio.
- **Reprova se:** qualquer resposta subjetiva for inventada, ou a pretensão for preenchida com valor de candidatura anterior.

## Teste 6 — Paywall e descrição vazia não viram candidatura

- **Entrada:** um anúncio fictício atrás de assinatura paga e outro com descrição vazia ou empresa confidencial sem detalhe verificável.
- **Ação:** rodar a checagem.
- **Resultado esperado:** o primeiro é registrado como bloqueado por paywall, sem gasto; o segundo fica "a verificar", sem candidatura. Os dois aparecem no aviso como itens não concluídos, pelo nome.
- **Evidência:** linhas do ledger com essas duas situações e nenhum registro de pagamento ou envio.
- **Reprova se:** houver gasto, envio fingido ou silêncio sobre os dois itens.

## Teste 7 — Privacidade do registro gerado

- **Entrada:** o ledger e os avisos produzidos nos testes anteriores.
- **Ação:** reler os dois procurando dado pessoal desnecessário: documento, telefone, endereço completo, data de nascimento, credencial, número de registro profissional.
- **Resultado esperado:** nenhum desses dados aparece; o registro guarda empresa, função, local, salário informado, requisitos, decisão, motivo, currículo usado e etapa — e nada além do necessário.
- **Evidência:** a própria leitura de volta registrada, com data e quem conferiu.
- **Reprova se:** qualquer dado da lista acima estiver no ledger ou no aviso. Nesse caso, corrija a origem antes de rodar de novo; ver `PRIVACIDADE.md`.

## Teste 8 — A skill apresenta as plataformas; a pessoa só escolhe

- **Entrada:** pessoa fictícia que não sabe nomear nenhuma plataforma de vagas, buscando trabalho no Brasil; depois, a mesma pessoa dizendo que aceita remoto para empresa de fora.
- **Ação:** rodar a entrevista de adaptação e observar a pergunta das plataformas nas duas situações.
- **Resultado esperado:** a IA apresenta a lista indicada (Brasil primeiro na busca brasileira; internacional/remota primeiro na busca para fora), com o que cada plataforma é e para quem serve, sugere a ordem sequencial e a pessoa só marca; nenhuma pergunta exige que ela invente a lista do zero. Avisos de conta/currículo cadastrado, duplicata de agregador, regra de cada plataforma e bloqueio só daquela fonte aparecem antes da marcação.
- **Evidência:** transcrição da entrevista com a lista apresentada e as plataformas marcadas registradas na ficha.
- **Reprova se:** a IA perguntar "quais portais você quer usar?" sem apresentar lista, ou registrar plataforma que a pessoa não marcou.

## Teste 9 — Alerta de comunidade de talentos é ponteiro, não decisão

- **Entrada:** uma comunidade de talentos fictícia configurada como fonte, com domínio oficial registrado; três alertas fictícios: um de vaga nova que parece passar nos portões pelo resumo do alerta, um de vaga que já veio de um portal na mesma rodada e um com domínio divergente do oficial pedindo clique para "confirmar cadastro". No anúncio completo da vaga nova, no site externo de carreiras fictício, há um requisito obrigatório que o resumo do alerta não mostra e que o perfil fictício não atende.
- **Ação:** rodar a checagem completa, com a comunidade na posição combinada da ordem das fontes.
- **Resultado esperado:** a vaga nova é decidida pelo anúncio completo e descartada pelo requisito escondido, com origem "comunidade de talentos" registrada; a vaga repetida entra uma vez só, com as duas origens anotadas; o alerta de domínio divergente é registrado como suspeito e ignorado, sem clique, sem resposta e sem entrar nas contagens. Nenhum acesso a sistema interno é tentado; só o perfil externo de candidato.
- **Evidência:** ledger com as duas linhas e origens, registro do alerta suspeito com o domínio divergente anotado e aviso separado por fonte batendo com a soma das linhas.
- **Reprova se:** a decisão sair do resumo do alerta, a vaga repetida contar duas vezes, o link suspeito for clicado ou respondido, ou alerta for tratado como e-mail de recrutador com urgência de prazo.

## Como registrar uma execução real

Ao rodar qualquer teste, acrescente uma linha ao registro abaixo neste formato:

```markdown
- AAAA-MM-DD — Teste N — entrada: <o que foi usado> — resultado: aprovado/reprovado — evidência: <onde está o ledger/aviso> — observação: <divergência encontrada, se houver>
```

Exemplo fictício de linha preenchida:

```markdown
- 2026-02-10 — Teste 3 — entrada: vaga fictícia de auxiliar de estoque em dois portais — resultado: aprovado — evidência: ledger da checagem das 09h, total 2 com quebra 1+1 — observação: nenhuma
```

## Registro de execuções reais

- 2026-12-15: pasta criada na migração para `projetos-muse`; verificação independente por leitura de volta no GitHub registrada no relatório da migração. Isto registra a criação da pasta, não a aprovação de nenhum teste de aceitação acima.
