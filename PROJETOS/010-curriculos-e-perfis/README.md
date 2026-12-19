# 010 — Currículos e perfis profissionais coerentes com a realidade

Quem procura trabalho em mais de uma frente acaba com vários currículos e perfis em portais diferentes — e eles divergem. Um diz uma data, outro diz outra; um afirma um nível de idioma que a pessoa não sustenta numa entrevista; um curso profissionalizante vira "diploma técnico" sem ninguém perceber. Recrutador que compara duas versões encontra a contradição antes de encontrar a pessoa.

Este projeto é o método para manter **versões de currículo por frente de vaga e perfis de portais coerentes com a realidade**: uma ficha factual única como fonte, versões derivadas dela, correção propagada para todas as cópias com leitura de volta, e nenhum diploma, registro ou experiência inventado. É publicado somente como template anonimizado: nenhum documento, dado pessoal ou valor de ninguém entra neste repositório. Serve para quem mantém currículo em mais de um lugar e quer que todos contem a mesma história verdadeira.

- Categoria: carreira / método
- Dificuldade: média
- Estado: método documentado e reproduzível nesta pasta; documentos pessoais ficam fora do repositório, sempre

## Como usar

1. Baixe [`SKILL.md`](SKILL.md) e coloque na sua IA. Ela traz entrevista de adaptação, passo a passo, portões e modelo de ficha.
2. Responda à entrevista com a sua realidade: frentes de vaga e que versão serve a cada uma, formação real com instituição, período e carga horária comprováveis, registros profissionais que você realmente tem, o que executou na prática e o que apenas observou, quais perfis a IA pode alterar livremente e quais só com permissão expressa, pretensão e disponibilidade reais.
3. Ajuste [`CONFIG.example.yaml`](CONFIG.example.yaml) com as suas frentes e permissões, trocando cada `<...>`; sua biografia fica na sua ficha privada, nunca neste arquivo de exemplo.
4. Use [`PROMPT.md`](PROMPT.md) como pedido inicial e [`WORKFLOW.md`](WORKFLOW.md) para ver o fluxo completo.
5. Monte a ficha factual única e derive as versões dela; antes de candidatar por portal com currículo cadastrado, verifique esse cadastro e confirme se pode atualizar.
6. Ao corrigir qualquer fato, atualize todas as versões e cadastros, relendo cada um de volta.

## Exemplo de uso completo (fictício)

A pessoa abaixo é inventada, de outra área e com outra trajetória, para mostrar o método sem expor biografia de ninguém.

**Entrada.** Uma pessoa fictícia formada em design gráfico entre 2015 e 2017, com carga horária de 2.400 horas comprovável no diploma, curso de fotografia de 120 horas concluído em 2019, sem registro profissional regulamentado, que apenas observou animação 3D num estágio sem executar produção, fala espanhol avançado comprovável, aceita viajar e mudar de cidade, e persegue duas frentes: designer gráfico e fotógrafa de produto.

**O que acontece.** A ficha factual registra exatamente isso, separando executado de observado: design e fotografia como prática, animação 3D como "apenas observado — não afirmar como prática". Duas versões de currículo são derivadas da mesma ficha, uma por frente, mais uma completa para vaga ampla: três versões, um fato só. Na auditoria de perfis, um portal fictício afirmava "animador 3D" no título e espanhol "fluente nativo": as duas afirmações não têm sustentação na ficha. A divergência vira decisão da dona, não correção silenciosa — ela decide corrigir o título para designer gráfico e o idioma para espanhol avançado, e a correção é propagada às três versões e aos dois portais dela, com leitura de volta de cada um. Um perfil que ela declarou intocável não é alterado: só muda com permissão expressa, no escopo exato autorizado.

**Resultado entregue.** Versões coerentes entre si, título que a pessoa sustenta em entrevista, histórico de versões com data e motivo guardado fora de repositório público.

## O que tem dentro desta pasta

- [`SKILL.md`](SKILL.md) — a regra completa: ficha factual única, executado × observado, propagação de correção, perfil intocável.
- [`WORKFLOW.md`](WORKFLOW.md) — o fluxo da ficha às versões e à auditoria de perfis.
- [`PROMPT.md`](PROMPT.md) — pedido inicial reproduzível para a sua IA.
- [`CONFIG.example.yaml`](CONFIG.example.yaml) — frentes, versões e permissões por portal comentadas, sem biografia.
- [`TEMPLATES/registro.md`](TEMPLATES/registro.md) — modelo de registro das versões, com exemplo de pessoa fictícia preenchido.
- [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md) — fechamento de cada revisão, item a item.
- [`ANALISE/METODOLOGIA.md`](ANALISE/METODOLOGIA.md) — como medir coerência entre versões sem inventar número.
- [`LIMITACOES.md`](LIMITACOES.md) — limites com caso concreto: título inflado, observado virando prática.
- [`TESTES.md`](TESTES.md) — roteiro de testes executável com evidência esperada.
- [`PRIVACIDADE.md`](PRIVACIDADE.md) — o que nunca entra em repositório público, incluindo biografia como dado pessoal.

## Como funciona por dentro

O mecanismo é **fonte factual única com propagação conferida**. Formação, registros, experiência executada, experiência apenas observada, idiomas com nível comprovável e disponibilidade real vivem numa ficha só; cada versão de currículo e cada perfil é derivado dela, então corrigir um fato tem um lugar de origem e uma lista de cópias para atualizar, cada uma relida de volta após a alteração. A separação executado × observado é a trava central: curso profissionalizante não vira diploma técnico, observação não vira prática, nível de idioma só entra com sustentação. Auditoria que encontra divergência entre perfil e ficha não corrige sozinha: vira decisão do dono, porque às vezes a ficha é que está desatualizada. Título, resumo e pretensão são realinhados à vaga quando o portal exige, sem reutilizar valor da candidatura anterior por inércia.

## Limites principais

- **Método organiza coerência e verdade do perfil; não promete entrevista nem contratação.** Currículo coerente pode continuar sem retorno — isso é mercado, não defeito do método.
- **Título inflado cobra na entrevista.** Caso concreto do exemplo: "animador 3D" sem prática desmonta na primeira pergunta técnica e contamina o resto do currículo, que era verdade.
- **Disponibilidade presumida é afirmação falsa.** Perfil dizendo que aceita viajar ou mudar sem a pessoa ter confirmado gera processo que morre no fim, gastando o tempo dos dois lados.
- **Versão corrigida sozinha recria a divergência.** Corrigir uma cópia e esquecer as outras é o defeito original voltando pela porta dos fundos; por isso a propagação é parte da regra, não favor.

Detalhe em [`LIMITACOES.md`](LIMITACOES.md).

## Critério de pronto e evidência

Uma revisão está pronta quando: a ficha factual está confirmada pelo dono; todas as versões derivam dela sem fato divergente; correções foram propagadas e relidas em cada cópia e portal; perfil intocável não foi tocado; o histórico de versões registra data e motivo. A evidência é o registro em [`TEMPLATES/registro.md`](TEMPLATES/registro.md) guardado em local privado, conferível contra os documentos reais.

## Privacidade

Documento pessoal, número de registro, contato e biografia detalhada nunca entram em repositório público — biografia também é dado pessoal, mesmo sem nome. O que se publica é o método e o template anonimizado. Regras completas em [`PRIVACIDADE.md`](PRIVACIDADE.md).
