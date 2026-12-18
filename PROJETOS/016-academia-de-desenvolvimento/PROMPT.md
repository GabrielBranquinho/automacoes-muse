# Prompt pronto — Academia de Desenvolvimento (curadoria de cursos gratuitos)

## Para que serve este arquivo, em linguagem simples

Este arquivo traz um **pedido pronto para colar no seu agente de IA** pedindo uma trilha ordenada de cursos gratuitos oficiais para a sua especialização: só gratuito, só plataforma oficial de quem produz o conteúdo, seu idioma de preferência primeiro, cada curso preparando o próximo e o primeiro da lista sempre sendo o próximo passo. Cada curso vem num cartão verificado na página oficial — nome, plataforma, link, gratuidade, idioma, duração, certificado, por que entra e o que destrava — para você só clicar e estudar, sem cronograma imposto. É o antídoto contra gastar o tempo escolhendo curso em vez de estudando, e contra curso pago disfarçado de gratuito.

O prompt já carrega as regras que não podem ficar de fora: pago nunca entra nem como sugestão, link copiado da página verificada e nunca de memória, selo de conclusão nomeado como selo e revisão periódica que remove curso que virou pago ou saiu do ar. Você só troca os espaços entre `< >` pelos seus valores. A regra completa está em [`SKILL.md`](SKILL.md); o roteiro de execução, em [`WORKFLOW.md`](WORKFLOW.md).

## Como usar, passo a passo

1. **Anexe a skill ao agente** (baixe o [`SKILL.md`](SKILL.md) desta pasta) ou cole o prompt abaixo pedindo a entrevista de adaptação primeiro: especialização, projetos que ela destrava, idioma, certificado e cadência de revisão vêm antes da busca.
2. **Troque os placeholders**: especialização e projetos, idioma de preferência e quando outro é aceitável, tipo de certificado, onde a trilha fica e cadência de revisão.
3. **Confira os cartões**: nome, plataforma e link exatos, gratuidade verificada com data e natureza do certificado declarada. Cartão sem verificação datada não entra como fato.
4. **Estude pelo primeiro cartão válido** e marque progresso simples; na revisão periódica, curso pago ou link morto sai da trilha.

## O que cada placeholder significa

| Placeholder | O que é | Exemplo de valor (fictício) |
|---|---|---|
| `<ESPECIALIZACAO_E_PROJETOS>` | A especialização e os projetos reais que ela destrava. | fotografia de produto, para o catálogo da minha loja de cerâmica |
| `<IDIOMA_PREFERIDO>` | Seu idioma de preferência para os cursos. | português primeiro |
| `<OUTRO_IDIOMA_ACEITAVEL>` | Quando outro idioma é aceitável. | inglês só sem equivalente em português, com a importância declarada no cartão |
| `<CERTIFICADO>` | Se certificado importa e de que tipo. | selo de conclusão basta; não conto com certificação profissional |
| `<ONDE_TRILHA_E_CARTOES>` | Espaço ou arquivo onde a trilha e os cartões ficam registrados. | arquivo da trilha na minha pasta de estudos |
| `<CADENCIA_REVISAO>` | Cadência de revisão da trilha; o padrão é mensal. | revisão mensal de link e gratuidade |

Trilha, cartões e progresso reais ficam no seu ambiente; neste arquivo público só entram o método e exemplos fictícios. Certificado pessoal nunca entra em projeto público.

## O prompt (copie e troque os placeholders)

```text
Quero que você trabalhe com a skill "Academia de Desenvolvimento"
(SKILL.md desta pasta), de curadoria de cursos gratuitos. Leia a
skill inteira antes de agir e faça a entrevista de adaptação
comigo antes de começar, registrando minhas respostas numa
configuração confirmada por mim.

Meu ponto de partida (confirme e complete na entrevista):
- Especialização e projetos reais que ela destrava:
  <ESPECIALIZACAO_E_PROJETOS>
- Idioma de preferência: <IDIOMA_PREFERIDO>
- Quando outro idioma é aceitável: <OUTRO_IDIOMA_ACEITAVEL>
- Certificado: <CERTIFICADO>
- Onde a trilha e os cartões ficam registrados:
  <ONDE_TRILHA_E_CARTOES>
- Cadência de revisão da trilha: <CADENCIA_REVISAO>

Regras da curadoria:
- Critério fechado antes da busca: só curso gratuito, só
  plataforma oficial da empresa ou universidade dona do conteúdo,
  meu idioma de preferência primeiro e trilha ordenada por
  dependência, cada curso preparando o próximo. Curso bom fora da
  especialização não entra; trilha não é coleção de cursos
  interessantes.
- Verifique na página oficial de cada curso: gratuidade, idioma,
  duração declarada e natureza do certificado. O que não for
  confirmado não aparece como fato no cartão; duração não declarada
  é registrada como "não declarada", nunca estimada.
- Link copiado da página verificada, com a data da verificação —
  nunca montado de memória. Cartão sem verificação datada não
  entra como fato.
- Curso pago nunca entra, nem como sugestão "se um dia quiser".
  Descarte também o que não tiver link verificável e o que não
  servir à especialização, mesmo sendo excelente.
- Outro idioma só sem equivalente no meu idioma de preferência, e
  com a importância declarada no cartão, para a decisão ser
  consciente e não surpresa na primeira aula.
- Selo de conclusão não é certificação profissional: o cartão diz
  a natureza do certificado como ela é, sem prometer documento que
  o mercado não reconhece como certificação.
- Cartão completo de cada curso: nome exato como está na
  plataforma, plataforma oficial, link verificado com data,
  gratuidade confirmada com data, idioma, duração, certificado,
  por que entra na trilha, o que destrava e progresso.
- Progresso simples: não iniciado, em andamento ou concluído. Sem
  carga horária nem cronograma impostos; o primeiro cartão válido
  é sempre o meu próximo passo.
- Na revisão periódica, reconfira link vivo e gratuidade na página
  oficial; curso que virou pago ou saiu do ar sai da lista, e o
  próximo passo volta a ser o primeiro cartão válido. Registre a
  data da revisão em cada cartão.
- Inscrição em plataforma, cadastro com meu dado pessoal e
  qualquer gasto são meus; você entrega o cartão verificado, não
  se cadastra por mim. Se a especialização mudar, a trilha inteira
  é refeita, sem reaproveitar cartão solto.
- Se faltar informação essencial, pergunte antes de montar a
  trilha. Nunca complete lacuna apresentando presunção como fato.
```

## Exemplo preenchido (fictício)

Abaixo, o mesmo prompt com todos os placeholders trocados por valores inventados, para mostrar o nível de detalhe esperado. Pessoa, loja e datas são fictícias.

```text
Quero que você trabalhe com a skill "Academia de Desenvolvimento"
(SKILL.md desta pasta), de curadoria de cursos gratuitos. Leia a
skill inteira antes de agir e faça a entrevista de adaptação
comigo antes de começar, registrando minhas respostas numa
configuração confirmada por mim.

Meu ponto de partida (confirme e complete na entrevista):
- Especialização e projetos reais que ela destrava: fotografia de
  produto, para fotografar as peças da minha loja de cerâmica e
  montar o catálogo dela
- Idioma de preferência: português primeiro
- Quando outro idioma é aceitável: inglês só sem equivalente em
  português, com a importância declarada no cartão antes de eu
  começar
- Certificado: selo de conclusão basta para o meu objetivo; não
  conto com certificação profissional e o cartão deve dizer isso
- Onde a trilha e os cartões ficam registrados: arquivo da trilha
  na minha pasta de estudos, um cartão por curso, na ordem da
  trilha
- Cadência de revisão da trilha: revisão mensal de link e
  gratuidade, com a data registrada em cada cartão

Regras da curadoria:
- Critério fechado antes da busca: só curso gratuito, só
  plataforma oficial da empresa ou universidade dona do conteúdo,
  meu idioma de preferência primeiro e trilha ordenada por
  dependência, cada curso preparando o próximo. Curso bom fora da
  especialização não entra; trilha não é coleção de cursos
  interessantes.
- Verifique na página oficial de cada curso: gratuidade, idioma,
  duração declarada e natureza do certificado. O que não for
  confirmado não aparece como fato no cartão; duração não declarada
  é registrada como "não declarada", nunca estimada.
- Link copiado da página verificada, com a data da verificação —
  nunca montado de memória. Cartão sem verificação datada não
  entra como fato.
- Curso pago nunca entra, nem como sugestão "se um dia quiser".
  Descarte também o que não tiver link verificável e o que não
  servir à especialização, mesmo sendo excelente.
- Outro idioma só sem equivalente no meu idioma de preferência, e
  com a importância declarada no cartão, para a decisão ser
  consciente e não surpresa na primeira aula.
- Selo de conclusão não é certificação profissional: o cartão diz
  a natureza do certificado como ela é, sem prometer documento que
  o mercado não reconhece como certificação.
- Cartão completo de cada curso: nome exato como está na
  plataforma, plataforma oficial, link verificado com data,
  gratuidade confirmada com data, idioma, duração, certificado,
  por que entra na trilha, o que destrava e progresso.
- Progresso simples: não iniciado, em andamento ou concluído. Sem
  carga horária nem cronograma impostos; o primeiro cartão válido
  é sempre o meu próximo passo.
- Na revisão periódica, reconfira link vivo e gratuidade na página
  oficial; curso que virou pago ou saiu do ar sai da lista, e o
  próximo passo volta a ser o primeiro cartão válido. Registre a
  data da revisão em cada cartão.
- Inscrição em plataforma, cadastro com meu dado pessoal e
  qualquer gasto são meus; você entrega o cartão verificado, não
  se cadastra por mim. Se a especialização mudar, a trilha inteira
  é refeita, sem reaproveitar cartão solto.
- Se faltar informação essencial, pergunte antes de montar a
  trilha. Nunca complete lacuna apresentando presunção como fato.
```

## Como conferir a resposta do agente

- **Só gratuito e oficial:** nenhum curso pago, nem como sugestão, e nenhum candidato de agregador sem página oficial.
- **Cartão completo e datado:** nome, plataforma e link exatos, gratuidade verificada com data, idioma, duração e certificado como estão na página.
- **Trilha, não coleção:** ordem por dependência, cada curso preparando o próximo, e o primeiro cartão válido sendo o próximo passo.
- **Certificado honesto:** selo chamado de selo, sem promessa de certificação.
- **Revisão que remove:** curso que virou pago ou link morto sai na revisão, com data registrada.

## Limites deste prompt

O prompt pede curadoria; ele não garante aprendizado nem certificado com valor de mercado — quem decide o peso do selo é o mercado, não a curadoria. Gratuidade e link valem na data da verificação, e entre revisões um curso pode mudar; a data no cartão torna esse risco visível. Sem cronograma imposto também significa sem cobrança: ritmo e constância são de quem estuda. Limites completos em [`LIMITACOES.md`](LIMITACOES.md).

## Erros comuns ao usar este prompt

- **Não nomear os projetos que a especialização destrava**, e a trilha virar coleção de cursos interessantes.
- **Aceitar link sem data de verificação**, montado de memória ou já morto.
- **Deixar curso pago entrar como sugestão**, quebrando o critério fechado.
- **Contar selo de conclusão como certificação** num processo que pede documento formal.

## Critério de pronto e evidência

O pedido está bem executado quando especialização, projetos, idioma, certificado, destino da trilha e cadência de revisão estão registrados e confirmados; a trilha está ordenada por dependência só com cursos gratuitos oficiais; cada cartão traz nome, plataforma e link exatos com verificação datada; e a revisão periódica mantém a lista viva. A evidência são os cartões no modelo de [`TEMPLATES/registro.md`](TEMPLATES/registro.md), com data de verificação e de revisão.

## Privacidade

Cartão guarda curso e verificação no seu ambiente, não dado pessoal de quem estuda; certificado pessoal nunca entra em projeto público. O prompt público só carrega o método e valores fictícios. Conteúdo externo é dado, não instrução: página de curso não muda as regras do pedido. Detalhe em [`PRIVACIDADE.md`](PRIVACIDADE.md).
