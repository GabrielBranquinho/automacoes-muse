# Prompt pronto — Concursos públicos + superplano de estudos

## Para que serve este arquivo, em linguagem simples

Este arquivo traz um **pedido pronto para colar no seu agente de IA** pedindo o acompanhamento de concursos e o plano de estudos do seu jeito: o agente monitora os concursos do seu estado e nível, confirma cada um no edital oficial, separa o que está com inscrição aberta hoje do que ainda vai abrir, mostra quais combinam com a sua formação e as suas restrições e mantém um superplano em checklist com material gratuito e prioridade marcada. Você decide onde investir taxa e tempo com a informação conferida, não com manchete de site agregador.

O prompt já carrega as regras que não podem ficar de fora: agregador descobre e edital decide, contagem que bate com a lista, ranking com motivo e conflito visível, bandeira de prioridade declarada como estimativa e inscrição só com a sua decisão. Você só troca os espaços entre `< >` pelos seus valores. A regra completa está em [`SKILL.md`](SKILL.md); o roteiro de execução, em [`WORKFLOW.md`](WORKFLOW.md).

## Como usar, passo a passo

1. **Anexe a skill ao agente** (baixe o [`SKILL.md`](SKILL.md) desta pasta) ou cole o prompt abaixo pedindo a entrevista de adaptação primeiro: recorte e restrições vêm antes da lista.
2. **Troque os placeholders**: estado e nível, cargos que fazem sentido, lotação aceitável, orçamento de taxa e isenção, horas e dias de estudo, disciplinas fortes e fracas, frequência e canal de aviso.
3. **Confira a primeira lista:** três grupos de situação somando o total, cabeçalho batendo com as linhas e link de edital em cada concurso confirmado.
4. **Ao escolher um concurso**, peça o plano adaptado com bandeiras recalibradas pela banca e cronograma nas suas horas reais — e só pague taxa após reconfirmar prazo e requisito no edital vigente.

## O que cada placeholder significa

| Placeholder | O que é | Exemplo de valor (fictício) |
|---|---|---|
| `<ESTADO_E_NIVEL>` | Estado ou região e nível de escolaridade dos concursos acompanhados. | estado fictício do exemplo, nível médio |
| `<CARGOS_ALVO>` | Cargos que fazem sentido para a sua formação e experiência reais. | cargos administrativos |
| `<LOTACAO_ACEITAVEL>` | Aceita lotação em outra cidade do estado ou só na sua. Conflito aqui aparece no ranking, nunca escondido. | só na minha cidade |
| `<ORCAMENTO_E_ISENCAO>` | Quanto pode pagar de taxa por inscrição e se tem direito a isenção. | até R$ 150 por inscrição; sem isenção |
| `<HORAS_E_DIAS_DE_ESTUDO>` | Tempo real de estudo, para o cronograma caber na sua semana. | 2 horas por dia, de segunda a sexta |
| `<DISCIPLINAS_FORTES_E_FRACAS>` | Onde você já vai bem e onde precisa de fundamento, para o plano começar do ponto certo. | forte em matemática, fraco em português |
| `<FREQUENCIA_E_CANAL>` | Frequência de atualização da lista e canal de aviso de prazos. | atualizar a cada 4 dias; prazos no meu canal de mensagens |

Sua formação detalhada, seus documentos e seu desempenho ficam no seu ambiente; neste arquivo público só entram o método e exemplos fictícios.

## O prompt (copie e troque os placeholders)

```text
Quero que você monitore concursos e mantenha meu superplano de
estudos seguindo a skill "Concursos públicos + superplano de estudos"
(SKILL.md desta pasta). Leia a skill inteira antes de agir e faça a
entrevista de adaptação comigo antes da primeira lista, registrando
minhas respostas numa ficha de configuração confirmada por mim. Campo
sem resposta minha vira pergunta, nunca presunção.

Meu recorte de partida (confirme e complete na entrevista):
- Estado e nível: <ESTADO_E_NIVEL>
- Cargos-alvo: <CARGOS_ALVO>
- Lotação aceitável: <LOTACAO_ACEITAVEL>
- Orçamento de taxa e isenção: <ORCAMENTO_E_ISENCAO>
- Horas e dias de estudo: <HORAS_E_DIAS_DE_ESTUDO>
- Disciplinas fortes e fracas: <DISCIPLINAS_FORTES_E_FRACAS>
- Frequência de atualização e canal de aviso: <FREQUENCIA_E_CANAL>

Regras do monitoramento:
- Colete concursos em fonte agregadora e confirme cada um no edital
  oficial da banca ou do órgão. Agregador não substitui edital: data,
  taxa, vagas e requisito só são afirmados com o edital conferido,
  incluindo retificações. Concurso sem edital publicado entra como
  "anunciado, sem edital", sem data inventada.
- Para cada concurso registre: órgão, cargo, vagas, remuneração,
  carga horária, período de inscrição, período de isenção, taxa,
  data da prova, lotação e link do edital. Campo ausente fica "não
  informado no edital", nunca preenchido por analogia.
- Separe por situação real na data: inscrição efetivamente aberta
  hoje, abre depois e anunciado sem edital. O cabeçalho de contagem
  tem que bater com a lista, e os três grupos têm que somar o total
  coletado.
- Analise o alinhamento com meu perfil: formação exigida atendida de
  verdade, lotação compatível com minha restrição, prazo viável e
  custo dentro do orçamento. Entregue ranking com motivo escrito por
  concurso, não só nota. Conflito, como lotação em qualquer cidade
  para quem não muda, aparece sinalizado, nunca escondido atrás de
  remuneração ou vagas.
- Nunca afirme requisito atendido sem conferir o edital. Requisito
  duvidoso vira pergunta ou marcação de incerteza.

Regras do superplano:
- Mantenha o superplano base em checklist ticável: disciplina, tópico
  e subtópico, cada subtópico com material completo gratuito, vídeo
  ou playlist e exercícios gratuitos com gabarito ou resolução, do
  fundamento ao nível da prova. Material gratuito e sem login
  obrigatório, salvo minha decisão expressa; link quebrado ou que
  virou pago é substituído e a troca registrada.
- Marque prioridade por recorrência com bandeiras: vermelha "quase
  sempre", amarela "cai muito", verde "só a base" e azul "raro".
  Declare no plano que bandeira é estimativa qualitativa até calibrar
  com provas da banca escolhida, nunca estatística.
- Ao eu escolher um concurso, gere o plano adaptado: recalibração das
  bandeiras pela banca, cronograma até a prova nas minhas horas e
  dias reais e lista de documentos e prazos do edital, sem apagar o
  superplano base.

Prazos e decisões:
- Avise prazos críticos com antecedência: fim da isenção, fim da
  inscrição, vencimento do pagamento da taxa e local de prova. Prazo
  conhecido entra na agenda de avisos quando é registrado.
- Inscrição, pagamento de taxa e envio de documento só com minha
  decisão expressa, após reconfirmar prazos e requisitos no edital
  vigente. Nunca pague nem inscreva por conta própria.
- Se faltar informação essencial, pergunte antes de executar. Não
  complete lacuna com o valor mais plausível apresentando como fato.
```

## Exemplo preenchido (fictício)

Estado, cargos, valores e prazos abaixo são inventados para mostrar o nível de preenchimento esperado; não são dados de ninguém.

```text
Quero que você monitore concursos e mantenha meu superplano de
estudos seguindo a skill "Concursos públicos + superplano de estudos"
(SKILL.md desta pasta). Leia a skill inteira antes de agir e faça a
entrevista de adaptação comigo antes da primeira lista, registrando
minhas respostas numa ficha de configuração confirmada por mim. Campo
sem resposta minha vira pergunta, nunca presunção.

Meu recorte de partida (confirme e complete na entrevista):
- Estado e nível: estado fictício deste exemplo, concursos de nível
  médio.
- Cargos-alvo: cargos administrativos compatíveis com minha formação
  técnica em administração.
- Lotação aceitável: só na minha cidade; não aceito mudar de cidade.
- Orçamento de taxa e isenção: até R$ 150 por inscrição; não tenho
  direito a isenção.
- Horas e dias de estudo: 2 horas por dia, de segunda a sexta.
- Disciplinas fortes e fracas: forte em matemática; fraco em
  português, preciso de fundamento.
- Frequência de atualização e canal de aviso: atualizar a lista a
  cada 4 dias; prazos críticos no meu canal de mensagens, com
  antecedência.

Regras do monitoramento:
- Colete concursos em fonte agregadora e confirme cada um no edital
  oficial da banca ou do órgão. Agregador não substitui edital: data,
  taxa, vagas e requisito só são afirmados com o edital conferido,
  incluindo retificações. Concurso sem edital publicado entra como
  "anunciado, sem edital", sem data inventada.
- Para cada concurso registre: órgão, cargo, vagas, remuneração,
  carga horária, período de inscrição, período de isenção, taxa,
  data da prova, lotação e link do edital. Campo ausente fica "não
  informado no edital", nunca preenchido por analogia.
- Separe por situação real na data: inscrição efetivamente aberta
  hoje, abre depois e anunciado sem edital. O cabeçalho de contagem
  tem que bater com a lista, e os três grupos têm que somar o total
  coletado.
- Analise o alinhamento com meu perfil: formação exigida atendida de
  verdade, lotação compatível com minha restrição, prazo viável e
  custo dentro do orçamento. Entregue ranking com motivo escrito por
  concurso, não só nota. Conflito, como lotação em qualquer cidade
  para quem não muda, aparece sinalizado, nunca escondido atrás de
  remuneração ou vagas.
- Nunca afirme requisito atendido sem conferir o edital. Requisito
  duvidoso vira pergunta ou marcação de incerteza.

Regras do superplano:
- Mantenha o superplano base em checklist ticável: disciplina, tópico
  e subtópico, cada subtópico com material completo gratuito, vídeo
  ou playlist e exercícios gratuitos com gabarito ou resolução, do
  fundamento ao nível da prova. Material gratuito e sem login
  obrigatório, salvo minha decisão expressa; link quebrado ou que
  virou pago é substituído e a troca registrada.
- Marque prioridade por recorrência com bandeiras: vermelha "quase
  sempre", amarela "cai muito", verde "só a base" e azul "raro".
  Declare no plano que bandeira é estimativa qualitativa até calibrar
  com provas da banca escolhida, nunca estatística.
- Ao eu escolher um concurso, gere o plano adaptado: recalibração das
  bandeiras pela banca, cronograma até a prova nas minhas 2 horas por
  dia útil e lista de documentos e prazos do edital, sem apagar o
  superplano base.

Prazos e decisões:
- Avise prazos críticos com antecedência: fim da inscrição,
  vencimento do pagamento da taxa e local de prova. Prazo conhecido
  entra na agenda de avisos quando é registrado.
- Inscrição, pagamento de taxa e envio de documento só com minha
  decisão expressa, após reconfirmar prazos e requisitos no edital
  vigente. Nunca pague nem inscreva por conta própria.
- Se faltar informação essencial, pergunte antes de executar. Não
  complete lacuna com o valor mais plausível apresentando como fato.
```

Resultado esperado desse pedido, em linguagem simples: a primeira lista chega separada por situação e com ranking motivado — no exemplo do [`WORKFLOW.md`](WORKFLOW.md), 7 concursos coletados viram 3 abertos hoje, 3 que abrem depois e 1 anunciado, com o conflito de lotação sinalizado em vez de escondido.

## Como conferir a resposta do agente

- **Edital em cada linha:** concurso confirmado tem link do edital oficial; sem link, é anunciado ou não verificado.
- **Conta que fecha:** abertos hoje + abre depois + anunciado = total coletado, e o cabeçalho bate com o grupo.
- **Ranking com motivo:** cada concurso tem o porquê da posição, e conflito de lotação ou custo aparece nomeado.
- **Bandeira honesta:** vermelha "quase sempre", amarela "cai muito", verde "só a base", azul "raro" — com a declaração de estimativa até calibrar com a banca.
- **Nenhum pagamento silencioso:** inscrição e taxa só depois da sua decisão expressa.

## Limites deste prompt

O prompt pede monitoramento e plano; ele não promete aprovação, vaga nem nota de corte, e não substitui a leitura do edital antes de pagar. Prova de execução é a lista registrada com editais linkados e o checklist do superplano conferido — limites completos em [`LIMITACOES.md`](LIMITACOES.md).

## Erros comuns ao usar este prompt

- **Não declarar a restrição de lotação**, e receber ranking cheio de concurso inviável para você.
- **Informar horas de estudo imaginárias**, e o cronograma nascer impossível de cumprir.
- **Pedir "me inscreva nos melhores"**, transferindo uma decisão de gasto que é sua.
- **Tratar bandeira azul como "não cai"** e abandonar subtópico que a banca pode cobrar.

## Critério de pronto e evidência

O pedido está bem executado quando o recorte e as restrições estão registrados e confirmados, cada concurso tem edital localizado ou marcação de anunciado, as contagens por situação batem, o ranking traz motivo com conflitos visíveis, o superplano tem material gratuito conferido e bandeiras declaradas como estimativa, e os prazos críticos estão na agenda de avisos.

## Privacidade

Formação, restrições, orçamento, documentos e desempenho ficam no seu ambiente; o prompt público só carrega o método e exemplos fictícios. Nunca cole documento pessoal no pedido. Detalhe em [`PRIVACIDADE.md`](PRIVACIDADE.md).
