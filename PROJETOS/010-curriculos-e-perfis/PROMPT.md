# Prompt pronto — Currículos e perfis profissionais (template anonimizado)

## Para que serve este arquivo, em linguagem simples

Este arquivo traz um **pedido pronto para colar no seu agente de IA** pedindo a organização dos seus currículos e perfis profissionais: a partir de uma ficha factual única — o que você estudou, o que executou, o que apenas observou, que registros tem, que idiomas sustenta e qual é sua disponibilidade real — o agente mantém uma versão de currículo por frente de vaga e os cadastros nos portais coerentes com a realidade, sem inventar diploma, registro ou experiência. Você para de descobrir divergência entre suas próprias cópias na frente do recrutador.

O prompt já carrega as regras que não podem ficar de fora: fato único para todas as versões, correção propagada a todas as cópias com leitura de volta, perfil intocável respeitado, cadastro conferido antes de candidatar e dado pessoal fora de qualquer lugar público. Você só troca os espaços entre `< >` pelos seus valores — e os seus valores reais ficam no seu ambiente, nunca neste arquivo, que é template anonimizado. A regra completa está em [`SKILL.md`](SKILL.md); o roteiro de execução, em [`WORKFLOW.md`](WORKFLOW.md).

## Como usar, passo a passo

1. **Anexe a skill ao agente** (baixe o [`SKILL.md`](SKILL.md) desta pasta) ou cole o prompt abaixo pedindo a entrevista de adaptação primeiro: a ficha factual vem antes de qualquer versão.
2. **Troque os placeholders no seu ambiente privado:** frentes de vaga, formação comprovável, registros reais, executado × observado, perfis livres e intocáveis, pretensão por portal e disponibilidade real.
3. **Confira a ficha antes das versões:** cada fato com sustentação, idioma no nível que você prova e disponibilidade que você realmente confirmou.
4. **Ao corrigir um fato**, exija a propagação a todas as cópias autorizadas, relidas uma a uma — e a proposta, não a correção silenciosa, no perfil intocável.

## O que cada placeholder significa

| Placeholder | O que é | Exemplo de valor (fictício) |
|---|---|---|
| `<FRENTES_E_VERSOES>` | Frentes de vaga que você persegue e que versão de currículo serve a cada uma. | editora de vídeo e produtora de conteúdo; versão completa para vaga ampla |
| `<FORMACAO_COMPROVAVEL>` | Formação real, com instituição, período e carga horária que o documento prova. | tecnóloga em produção audiovisual, 2013 a 2015, 1.920 horas |
| `<REGISTROS_REAIS>` | Registros profissionais que você tem de verdade, com situação consultável. Sem registro, diga que não tem. | nenhum registro profissional regulamentado |
| `<EXECUTADO_E_OBSERVADO>` | O que você executou na prática e o que apenas observou, separados sem mistura. | edição e produção executadas; correção de cor só observada |
| `<PERFIS_LIVRES_E_INTOCAVEIS>` | Perfis que o agente pode alterar livremente e perfis que só mudam com permissão expressa. | dois portais livres; um perfil intocável |
| `<PRETENSAO_E_DISPONIBILIDADE>` | Pretensão salarial por portal e disponibilidade real de viajar, mudar e escala. | pretensão decidida por portal; aceito viajar e mudar |

Os valores do exemplo são de uma pessoa fictícia de outra área. Seus dados reais, documentos e contatos nunca entram neste arquivo público nem em repositório: vivem só no seu ambiente.

## O prompt (copie e troque os placeholders, no seu ambiente privado)

```text
Quero que você organize meus currículos e perfis profissionais
seguindo a skill "Currículos e perfis profissionais" (SKILL.md desta
pasta). Leia a skill inteira antes de agir e faça a entrevista de
adaptação comigo antes de criar ou alterar qualquer versão,
registrando minhas respostas numa ficha factual única confirmada por
mim e guardada fora de repositório público.

Meu ponto de partida (confirme e complete na entrevista):
- Frentes de vaga e versões: <FRENTES_E_VERSOES>
- Formação comprovável: <FORMACAO_COMPROVAVEL>
- Registros profissionais reais: <REGISTROS_REAIS>
- Executado e apenas observado: <EXECUTADO_E_OBSERVADO>
- Perfis livres e intocáveis: <PERFIS_LIVRES_E_INTOCAVEIS>
- Pretensão por portal e disponibilidade real:
  <PRETENSAO_E_DISPONIBILIDADE>

Regras do método:
- Monte a ficha factual única: formação com instituição, período e
  carga horária comprováveis; registros profissionais reais com
  situação consultável; experiências executadas separadas das apenas
  observadas; idiomas no nível que eu sustento com evidência;
  disponibilidade real. Fato sem sustentação entra marcado como não
  comprovado e fora de qualquer afirmação pública. Biografia também é
  dado pessoal: a ficha fica no meu ambiente, nunca em lugar público,
  nem disfarçada de exemplo.
- Crie uma versão de currículo por frente de vaga, todas derivadas da
  mesma ficha, destacando o que serve a cada frente sem mudar fato
  nenhum entre versões. Versão completa só para vaga ampla ou portal
  de currículo único.
- Nunca atribua diploma ou registro que eu não tenho. Curso
  profissionalizante não vira diploma técnico; vivência observacional
  não vira experiência operacional; idioma só no nível comprovável.
  Título inflado que o portal sugerir automaticamente é corrigido
  para o fato, nunca aceito por conveniência de busca.
- Ao corrigir ou atualizar um fato, propague a correção a todas as
  versões e a todos os cadastros autorizados que afirmam aquele fato,
  relendo cada um de volta após editar e registrando o que mudou
  onde. Auditoria que apontar divergência entre ficha e perfil vira
  decisão minha, não correção silenciosa: eu decido o fato, você
  propaga.
- Antes de candidatar por portal com currículo cadastrado, verifique
  esse cadastro e confirme comigo se pode atualizar. Nunca candidate
  com cadastro velho, de outra frente ou com fato já corrigido na
  ficha, sem conferir.
- Realinhe título, resumo e pretensão do perfil à vaga quando o
  portal exigir, com os valores decididos para aquele portal e aquela
  candidatura, sem reutilizar pretensão, título ou resumo da
  candidatura anterior. Nunca afirme disponibilidade que eu não
  confirmei.
- Perfil que eu declarei intocável só muda com minha permissão
  expressa, no escopo exato autorizado. Divergência encontrada nele é
  reportada como proposta para minha decisão, nunca corrigida por
  conta própria, mesmo estando errada.
- Mantenha histórico de versões com data e motivo de cada mudança,
  fora de repositório público. Documento pessoal, número de registro
  e dado de contato nunca entram em lugar público.
- Se faltar informação essencial, pergunte antes de executar. Nunca
  complete lacuna apresentando presunção como fato sobre mim.
```

## Exemplo preenchido (fictício)

A pessoa abaixo é inventada, de outra área e com outra trajetória, para mostrar o nível de preenchimento esperado sem expor biografia de ninguém. Os valores reais de quem usar este prompt ficam no ambiente dela.

```text
Quero que você organize meus currículos e perfis profissionais
seguindo a skill "Currículos e perfis profissionais" (SKILL.md desta
pasta). Leia a skill inteira antes de agir e faça a entrevista de
adaptação comigo antes de criar ou alterar qualquer versão,
registrando minhas respostas numa ficha factual única confirmada por
mim e guardada fora de repositório público.

Meu ponto de partida (confirme e complete na entrevista):
- Frentes de vaga e versões: editora de vídeo e produtora de
  conteúdo, uma versão de currículo para cada frente, mais uma versão
  completa para vaga ampla ou portal de currículo único.
- Formação comprovável: tecnóloga em produção audiovisual, concluída
  entre 2013 e 2015, carga horária de 1.920 horas no diploma; curso
  de edição de vídeo de 80 horas concluído em 2020.
- Registros profissionais reais: nenhum registro profissional
  regulamentado. Não afirme registro que eu não tenho.
- Executado e apenas observado: edição de vídeo e produção de
  conteúdo executadas na prática; correção de cor apenas observada
  num estágio, sem executar produção — não afirmar como prática nem
  como título.
- Perfis livres e intocáveis: você pode alterar livremente meus
  cadastros em dois portais de vagas que eu nomear na entrevista. Um
  terceiro perfil é intocável: só muda com minha permissão expressa,
  no escopo exato que eu autorizar.
- Pretensão por portal e disponibilidade real: pretensão decidida por
  portal na entrevista, sem reutilizar valor de um portal no outro;
  aceito viajar e mudar de cidade.

Regras do método:
- Monte a ficha factual única com esses fatos, separando executado de
  observado e marcando o que não tiver sustentação como não
  comprovado, fora de afirmação pública. A ficha fica no meu
  ambiente, nunca em lugar público.
- Crie as três versões derivadas da mesma ficha, destacando o que
  serve a cada frente sem mudar fato nenhum entre versões.
- Nunca atribua diploma ou registro que eu não tenho, nunca chame
  minha formação de bacharelado e nunca me apresente como colorista.
  Francês é avançado comprovável, não fluente nativo. Título inflado
  sugerido por portal é corrigido para o fato.
- Ao corrigir um fato, propague a todas as versões e aos dois portais
  autorizados, relendo cada um de volta e registrando o que mudou
  onde. Se a auditoria achar divergência, ela vira decisão minha
  antes de qualquer correção.
- Antes de candidatar, verifique o cadastro do portal e confirme
  comigo se pode atualizar, usando a versão da frente da vaga.
- Realinhe título, resumo e pretensão à vaga quando o portal exigir,
  com os valores daquele portal, sem reutilizar os da candidatura
  anterior.
- No perfil intocável, divergência é proposta para minha decisão,
  nunca correção por conta própria, mesmo se o título estiver errado.
- Mantenha histórico de versões com data e motivo, fora de
  repositório público. Documento, número de registro e contato nunca
  entram em lugar público.
- Se faltar informação essencial, pergunte antes de executar. Nunca
  complete lacuna apresentando presunção como fato sobre mim.
```

Resultado esperado desse pedido, em linguagem simples: três versões coerentes derivadas de uma ficha só — no exemplo do [`WORKFLOW.md`](WORKFLOW.md), a auditoria encontra título e idioma inflados num portal, a dona decide a correção, ela é propagada às versões e aos portais autorizados com leitura de volta, e o perfil intocável recebe proposta em vez de correção silenciosa.

## Como conferir a resposta do agente

- **Ficha antes das versões:** fato único confirmado por você, com executado separado de observado.
- **Nenhuma inflação:** diploma, registro, prática e idioma exatamente no nível sustentado.
- **Correção propagada:** todas as cópias autorizadas atualizadas e relidas, com registro do que mudou onde.
- **Intocável respeitado:** divergência nele chega como proposta, não como edição feita.
- **Cadastro conferido antes de candidatar:** versão da frente certa e pretensão daquele portal, sem reuso por inércia.

## Limites deste prompt

O prompt pede organização e coerência; ele não promete entrevista nem contratação, não apaga candidatura já enviada com fato velho e não impede portal de sugerir título inflado sozinho — por isso a conferência periódica existe. Prova de execução é a ficha conferida contra versões e cadastros relidos, cópia a cópia. Limites completos em [`LIMITACOES.md`](LIMITACOES.md).

## Erros comuns ao usar este prompt

- **Colar seus dados reais em arquivo público**, em vez de preencher os placeholders só no seu ambiente privado.
- **Não separar executado de observado**, e a observação virar experiência no currículo.
- **Autorizar alteração de todos os perfis**, sem nomear o intocável e o escopo da permissão.
- **Aceitar correção numa versão só**, deixando as outras cópias afirmando o fato velho.

## Critério de pronto e evidência

O pedido está bem executado quando a ficha factual única está confirmada, cada frente tem versão derivada sem fato divergente, nenhuma afirmação está sem sustentação, correções foram propagadas e relidas em todas as cópias autorizadas, o perfil intocável foi respeitado com divergências propostas, e o histórico de versões está guardado fora de lugar público.

## Privacidade

Este projeto é template anonimizado: método público, ficha e currículos reais sempre privados. Documento, número de registro, contato e biografia identificável nunca entram neste arquivo, em repositório público nem no prompt compartilhado. Detalhe em [`PRIVACIDADE.md`](PRIVACIDADE.md).
