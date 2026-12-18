# 016 — Academia de Desenvolvimento — curadoria de cursos gratuitos

Catálogo de curso gratuito é infinito e desordenado: a pessoa gasta o tempo escolhendo em vez de estudando, cai em curso pago disfarçado de gratuito, em link morto ou em conteúdo em outro idioma sem necessidade. O problema não é falta de curso — é falta de curadoria com critério fechado.

Este projeto monta uma **trilha ordenada de cursos gratuitos oficiais** para uma especialização: só gratuito, só plataforma oficial de quem produz o conteúdo, idioma de preferência primeiro, cada curso preparando o próximo e o primeiro da lista sempre sendo o próximo passo. Cada curso vira um cartão verificado na página oficial — nome, plataforma, link, gratuidade, idioma, duração, certificado, por que entra e o que destrava. Quem estuda só clica e faz, sem carga horária nem cronograma impostos. Serve para quem quer desenvolver uma capacidade ligada a projetos reais sem transformar a escolha do curso num segundo trabalho.

- Categoria: curadoria / educação
- Dificuldade: média
- Estado: método documentado e reproduzível nesta pasta; gratuidade e link valem na data da verificação registrada em cada cartão

## Como usar

1. Baixe [`SKILL.md`](SKILL.md) e copie para a pasta de skills do seu agente. Ela traz entrevista de adaptação, passo a passo, portões, configuração e modelo de cartão.
2. Responda à entrevista: qual a especialização e quais projetos reais ela destrava, idioma de preferência e quando outro idioma é aceitável, certificado importa e de que tipo, onde a trilha e os cartões ficam, cadência de revisão.
3. Ajuste [`CONFIG.example.yaml`](CONFIG.example.yaml) com os seus valores, trocando cada `<...>`.
4. Use [`PROMPT.md`](PROMPT.md) como pedido inicial e [`WORKFLOW.md`](WORKFLOW.md) para ver o fluxo da curadoria à revisão.
5. Estude pelo primeiro cartão válido da trilha; marque progresso simples — não iniciado, em andamento ou concluído.
6. Na revisão periódica, reconfira link vivo e gratuidade; curso que virou pago ou saiu do ar sai da lista.

Inscrição em plataforma, cadastro com dado pessoal e qualquer gasto são seus: a curadoria entrega o cartão verificado, não se cadastra por você.

## Exemplo de uso completo (fictício)

Curso, plataforma, link e datas abaixo são inventados para mostrar o método; não é um curso real.

**Entrada.** Uma pessoa fictícia quer produzir o próprio podcast caseiro e define a especialização "edição de áudio", português primeiro, selo de conclusão basta, revisão mensal.

**O que acontece.** A busca só em plataformas oficiais encontra candidatos; cada um é verificado na página oficial antes de virar cartão. O primeiro cartão da trilha fica assim:

- **Nome:** Fundamentos de Gravação e Edição de Áudio (curso fictício deste exemplo)
- **Plataforma:** Escola Exemplo de Mídia (plataforma fictícia deste exemplo)
- **Link:** `https://exemplo.invalid/cursos/edicao-de-audio` (link fictício; num cartão real, o link verificado na página oficial)
- **Gratuito confirmado:** sim, verificado na página em 2026-01-15
- **Idioma:** português
- **Duração:** carga declarada na página, 6 horas
- **Certificado:** selo de conclusão, não é certificação profissional
- **Por que entra:** captação limpa e corte básico antes de qualquer tratamento avançado; sem isso, o resto da trilha não se sustenta
- **O que destrava:** gravar e editar o primeiro episódio do podcast caseiro
- **Progresso:** em andamento
- **Última revisão:** 2026-01-15

O critério fechado aparece no que fica de fora: um curso excelente de mixagem avançada, pago, não entra nem como sugestão; um curso gratuito de fotografia, fora da especialização, também não entra. A trilha continua sendo sequência de uma capacidade, não vitrine de cursos bons.

**Resultado entregue.** Trilha ordenada por dependência, próximo passo óbvio e nenhum cartão prometendo o que a página oficial não declarou.

## O que tem dentro desta pasta

- [`SKILL.md`](SKILL.md) — a regra completa: critério fechado, verificação na fonte, cartão, trilha ordenada e revisão.
- [`WORKFLOW.md`](WORKFLOW.md) — o fluxo da especialização à revisão periódica.
- [`PROMPT.md`](PROMPT.md) — pedido inicial reproduzível para a sua IA.
- [`CONFIG.example.yaml`](CONFIG.example.yaml) — especialização, projetos, idioma, certificado e revisão comentados.
- [`TEMPLATES/registro.md`](TEMPLATES/registro.md) — modelo de cartão de curso e registro da trilha, com exemplo preenchido.
- [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md) — fechamento de cada trilha e de cada revisão, item a item.
- [`ANALISE/METODOLOGIA.md`](ANALISE/METODOLOGIA.md) — como medir progresso e qualidade da curadoria sem inventar número.
- [`LIMITACOES.md`](LIMITACOES.md) — limites com caso concreto: selo não é certificação, gratuidade datada.
- [`TESTES.md`](TESTES.md) — roteiro de testes executável, incluindo curso pago sugerido que não pode entrar.
- [`PRIVACIDADE.md`](PRIVACIDADE.md) — cartão registra curso e verificação, não dado pessoal de quem estuda; certificado pessoal fica fora de repositório público.

## Como funciona por dentro

O mecanismo é **critério fechado com verificação na fonte**. Fechado: só gratuito, só plataforma oficial de quem produz o conteúdo, idioma de preferência primeiro, trilha ordenada por dependência — o critério decide antes da busca, então a curadoria não vira negociação curso a curso. Curso republicado em site de terceiros pode estar desatualizado, incompleto ou virar isca de cadastro, por isso a fonte é a plataforma oficial. Verificação na fonte: gratuidade, idioma, duração e natureza do certificado são confirmados na página oficial, com data, porque catálogo muda e link montado de memória é o defeito clássico de curadoria — parece certo, leva à página errada ou a lugar nenhum, e quem estuda perde o tempo que a curadoria existia para economizar. O que a página não declara aparece como "não declarado", nunca completado com o plausível. A revisão periódica fecha o ciclo: sem ela, a trilha apodrece em silêncio e a pessoa descobre o link morto na hora de estudar.

## Limites principais

- **Curadoria não garante aprendizado nem certificado com valor de mercado.** Caso concreto: curso gratuito oficial concluído com selo de conclusão pode não valer nada num processo que pede certificação. O cartão declara a natureza do certificado para a expectativa ser correta; quem decide o peso dele é o mercado.
- **Gratuidade e link valem na data da verificação.** Entre revisões, um curso pode virar pago ou sair do ar; a data da última conferência no cartão torna esse risco visível. Curso pago nunca entra, nem como sugestão "se um dia quiser"; virou pago depois, sai na revisão.
- **Trilha ordenada pressupõe a especialização escolhida.** Se ela mudar, a trilha inteira é refeita; cartão reaproveitado de outra especialização quebra a dependência entre os cursos.
- **Sem cronograma imposto também significa sem cobrança.** A skill mantém a trilha pronta e o próximo passo óbvio; ritmo e constância são de quem estuda. Outro idioma só entra sem equivalente no idioma de preferência, com a importância declarada no cartão.

Detalhe em [`LIMITACOES.md`](LIMITACOES.md).

## Critério de pronto e evidência

Uma trilha está pronta quando: está ordenada por dependência, com o próximo passo sendo o primeiro cartão válido; cada cartão traz link e gratuidade verificados na página oficial, com data; idioma, duração e natureza do certificado estão declarados como na página, ou como "não declarado"; a revisão periódica está registrada, com curso pago ou link morto removido quando encontrado. A evidência são os cartões em [`TEMPLATES/registro.md`](TEMPLATES/registro.md), conferíveis nas páginas oficiais linkadas.

## Privacidade

Cartão registra curso, verificação e progresso simples — não dado pessoal de quem estuda, e certificado pessoal nunca entra em repositório público. Regras completas em [`PRIVACIDADE.md`](PRIVACIDADE.md).
