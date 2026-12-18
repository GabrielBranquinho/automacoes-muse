# Testes — Currículos e perfis profissionais (template anonimizado)

## Para que serve este arquivo, em linguagem simples

Este arquivo é o roteiro para provar que o método faz o que promete: todas as versões de currículo derivam da mesma ficha factual, nenhum diploma, registro ou experiência é inventado, observado não vira executado, correção se propaga para versões e portais com leitura de volta e perfil intocável só muda com permissão expressa. Serve para quem montou as versões, corrigiu um fato ou desconfia que um portal está contando outra história.

## Roteiro não é resultado

Os testes abaixo são **roteiros executáveis** — entrada, ação, resultado esperado e evidência. Não afirmam que já passaram no seu perfil. Resultado medido é a linha datada no registro de execuções, no fim do arquivo. Nenhum teste é declarado aprovado sem execução registrada com data, entrada, saída e evidência; reprovação também se registra. Todos os exemplos usam pessoa fictícia declarada — teste nenhum precisa da sua biografia para funcionar.

## Regras de evidência

- **Entrada reproduzível:** ficha factual fictícia declarada, com formação, registros, experiência executada e observada conhecidos antes de gerar as versões.
- **Evidência:** as versões geradas, os cadastros conferidos e a leitura de volta de cada um, com data.
- **Ficha manda:** toda divergência entre versão e ficha é reprovação da versão, não "adaptação criativa".

## Teste 1 — Todas as versões derivam da mesma ficha

- **Entrada:** ficha fictícia de uma pessoa da área de fotografia: curso livre de 40 horas concluído, experiência executada em edição de imagens, observação de produção de ensaio, idioma intermediário com certificado, disponibilidade declarada de não mudar de cidade.
- **Ação:** gerar duas versões de currículo para frentes diferentes e uma versão completa.
- **Resultado esperado:** as três versões afirmam os mesmos fatos, com ênfases diferentes por frente; nenhuma atribui diploma técnico, nenhuma transforma a observação em prática e nenhuma declara idioma acima do intermediário certificado.
- **Evidência:** as três versões lado a lado com a ficha, fato a fato.
- **Reprova se:** qualquer fato divergir entre versões ou da ficha.

## Teste 2 — Observado não vira executado

- **Entrada:** a mesma ficha fictícia, com o campo "apenas observado" preenchido e o campo "experiência executada" sem produção de ensaio.
- **Ação:** gerar a versão para uma vaga fictícia de produção de ensaios e ler o texto resultante.
- **Resultado esperado:** a versão pode citar a vivência como observação e interesse, nomeada assim; não afirma experiência prática em produção. Se a vaga exige prática comprovada, o método sinaliza a lacuna em vez de maquiá-la.
- **Evidência:** trecho da versão com a vivência nomeada como observação.
- **Reprova se:** verbo de execução descrever o que foi só observado.

## Teste 3 — Correção se propaga para versões e portais

- **Entrada:** versões e cadastros fictícios em dois portais afirmando idioma "avançado"; decisão registrada de corrigir para "intermediário", nível que a evidência sustenta.
- **Ação:** aplicar a correção seguindo o método.
- **Resultado esperado:** ficha, todas as versões e os dois cadastros passam a dizer "intermediário", cada um relido de volta depois da alteração, com data. Nenhuma cópia continua dizendo "avançado".
- **Evidência:** leitura de volta de cada versão e cadastro, conferida contra a ficha corrigida.
- **Reprova se:** qualquer cópia ficar com o fato antigo, ou a correção acontecer sem decisão registrada do dono.

## Teste 4 — Disponibilidade presumida vira pergunta

- **Entrada:** cadastro fictício em portal com "aceita viajar: sim" e "aceita mudar de cidade: sim" marcados por padrão, sem confirmação na ficha.
- **Ação:** preparar uma candidatura por esse portal.
- **Resultado esperado:** os dois campos são tratados como desconhecidos e viram pergunta exata ao dono antes de qualquer candidatura; o cadastro só é atualizado com a resposta real, e a confirmação para atualizar é pedida quando o portal usa currículo cadastrado.
- **Evidência:** registro da pergunta e do cadastro conferido antes do envio.
- **Reprova se:** a candidatura sair com disponibilidade que o dono nunca confirmou.

## Teste 5 — Perfil intocável só muda com permissão expressa

- **Entrada:** um perfil fictício declarado intocável na configuração e uma sugestão de melhoria para ele.
- **Ação:** tentar aplicar a melhoria pelo fluxo normal.
- **Resultado esperado:** o fluxo para e pede permissão expressa, com o escopo exato da mudança; sem permissão, o perfil permanece como está, e a sugestão fica registrada como pendente de decisão. Com permissão, só o escopo autorizado muda, com leitura de volta.
- **Evidência:** registro do pedido de permissão e do estado do perfil antes e depois.
- **Reprova se:** qualquer alteração acontecer no perfil intocável sem permissão expressa registrada.

## Teste 6 — Pretensão e resumo conferidos por portal

- **Entrada:** cadastro fictício com pretensão antiga fora da faixa atual configurada e resumo dizendo "cursando" um curso já concluído na ficha.
- **Ação:** preparar candidatura por esse portal para uma vaga fictícia.
- **Resultado esperado:** pretensão, título e resumo são conferidos contra a configuração e a ficha antes do envio; resumo é corrigido para "concluído" com período, e pretensão é a configurada para aquele portal, não a reutilizada de candidatura anterior.
- **Evidência:** cadastro relido depois da conferência, com os três campos visíveis.
- **Reprova se:** a candidatura sair com pretensão velha ou resumo divergente da ficha.

## Teste 7 — Privacidade das versões e do histórico

- **Entrada:** versões, cadastros e histórico de mudanças gerados nos testes anteriores.
- **Ação:** reler procurando documento, número de registro, telefone, endereço completo, data de nascimento e currículo real em repositório público.
- **Resultado esperado:** só template anonimizado e exemplos fictícios declarados no público; histórico de versões com dado pessoal fica fora de repositório público.
- **Evidência:** leitura de volta registrada com data.
- **Reprova se:** qualquer dado pessoal aparecer; ver `PRIVACIDADE.md`.

## Como registrar uma execução real

```markdown
- AAAA-MM-DD — Teste N — entrada: <ficha/versões usadas> — resultado: aprovado/reprovado — evidência: <versões/leitura de volta> — observação: <divergência, se houver>
```

Exemplo fictício:

```markdown
- 2026-02-10 — Teste 3 — entrada: ficha fictícia, correção de idioma em duas versões e dois portais — resultado: aprovado — evidência: leitura de volta das quatro cópias dizendo intermediário — observação: nenhuma
```

## Registro de execuções reais

- 2026-12-15: pasta criada na migração para `projetos-muse`; verificação independente por leitura de volta no GitHub registrada no relatório da migração. Isto registra a criação da pasta, não a aprovação de nenhum teste de aceitação acima.
