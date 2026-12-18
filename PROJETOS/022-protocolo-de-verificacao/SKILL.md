---
name: protocolo-de-verificacao
description: Protocolo para não afirmar número, contagem, status nem "está feito" a partir da memória — só a partir da fonte conferida por leitura real, declarando "não conferido" quando não houve conferência; com estado externo enxuto (fato + onde conferir) atualizado no mesmo ciclo por quem executa, proibição de paralelismo sem estado externo comum atualizado, rotulagem honesta de fato conferido, inferência e proposta, correção do dono virando regra registrada na hora e verificador independente antes de declarar pronto o que se publica com o próprio nome.
---

# Protocolo de verificação e estado externo

Arquivo autossuficiente: baixe este `.md`, coloque na sua IA (Muse, Claude Code ou outra) e peça para executar. A IA deve fazer a entrevista de adaptação abaixo antes de começar e nunca presumir os dados do autor original. Genérico aqui significa **adaptável por placeholders**, nunca raso: o método vem completo, com mecanismo, exemplo preenchido e limites; os valores são os seus.

## O que é, em linguagem simples

Imagine uma biblioteca comunitária fictícia recebendo caixas de livros doados. Alguém pergunta "quantos já foram catalogados?" e a resposta sai de cabeça: "uns 180 de 240, faltam 60". O número parece razoável, fecha a conta e ninguém confere. Semanas depois, a lista pública sai com o nome da biblioteca — e a contagem real era outra: parte dos "catalogados" estava só com a ficha começada, e 12 dos 240 itens eram revistas, que nem entravam no acervo de livros. Ninguém mentiu; o erro foi afirmar a partir da memória como se fosse fato conferido.

Com agente de IA trabalhando por você acontece o mesmo, só que mais rápido e com mais confiança aparente: o agente relata contagens que copiou do relato anterior, declara "pronto" sem reler o que publicou, completa dado faltante com o valor mais plausível e apresenta inferência como fato. Este protocolo é a disciplina que impede isso. Ele tem seis regras:

1. **Número, contagem, status e "está feito" só se afirmam a partir da fonte conferida por leitura real** — nunca da memória, do contexto da conversa ou do relato anterior. Sem conferência, a afirmação sai declarada explicitamente como **"não conferido"**. "Não conferido" não é vergonha nem burocracia: é o rótulo honesto que separa o que você sabe do que você acha que sabe.
2. **O que precisa ser lembrado mora em estado externo, não na cabeça.** Coerências entre números, números-fonte, decisões tomadas e distinções que importam (o que conta e o que não conta num total, por exemplo) são anotados num artefato legível — memória do agente, checklist, arquivo do projeto. A anotação é enxuta: **o fato e onde conferir**, não a transcrição de tudo. Confiar na própria cabeça é o erro; o estado externo é a correção.
3. **Estado externo atualizado é obrigação de quem executa.** Ao concluir ou mudar qualquer coisa, quem executou atualiza o estado externo **no mesmo ciclo**, antes de declarar pronto. **Paralelismo sem estado externo comum atualizado é proibido:** duas frentes trabalhando ao mesmo tempo sobre o mesmo trabalho só existem se as duas leem e atualizam o mesmo estado; frente paralela com estado próprio, ou com estado comum desatualizado, produz número que ninguém consegue conferir depois.
4. **Honestidade de rotulagem.** Fato conferido, inferência e proposta são apresentados como o que são, com confiança proporcional à evidência. Dado faltante nunca é completado com o mais plausível e apresentado como fato: falta de dado se declara, e se busca ou se pergunta. Seja honesto, simplesmente.
5. **Correção do dono vira regra registrada na hora.** Quando quem é dono do trabalho corrige alguma coisa — um critério, uma distinção, um jeito de contar —, a correção não fica só na conversa: vira regra escrita no estado externo no mesmo ciclo, para valer para todos os casos seguintes do mesmo padrão, não só para o caso da vez.
6. **Verificador independente antes de declarar pronto o que se publica com o próprio nome.** Quem faz não verifica o próprio trabalho. Antes de publicar, enviar ou declarar pronto algo que leva o seu nome, outra pessoa ou outro agente — que não executou — confere contra a fonte e dá o veredito. O executor pode conferir o próprio trabalho quantas vezes quiser; isso é revisão, não verificação independente.

## Quando usar / quando não usar

Use sempre que o trabalho produz afirmações que alguém vai usar para decidir: contagens, status, percentuais, "está feito", listas públicas, relatórios, números que vão para vitrine, currículo, proposta ou publicação com o seu nome. Use principalmente quando há agente de IA executando, porque agente afirma com a mesma fluência o fato conferido e o chute plausível — sem o protocolo, os dois chegam com a mesma cara. Use também quando mais de uma frente trabalha no mesmo assunto, porque é aí que o estado "na cabeça de cada um" diverge em silêncio.

Não use como desculpa para travar trabalho trivial e reversível: conferir na fonte o número que ninguém vai usar para nada é custo sem benefício, e o protocolo manda declarar "não conferido", não proíbe afirmar sem conferir quando a afirmação é barata de corrigir e ninguém decide com ela. Não use para substituir julgamento: o protocolo garante que o número afirmado é o número da fonte e que inferência está rotulada; ele não garante que a fonte esteja certa, que o critério seja o critério certo ou que a decisão tomada com o número conferido seja boa. E não confunda estado externo com arquivo morto: anotar tudo e nunca reler é só uma cabeça externa igualmente ignorada.

## As seis regras, uma a uma

**Regra 1 — só da fonte conferida, ou "não conferido".** Antes de afirmar número, contagem, status ou conclusão, pergunte: eu li isso agora na fonte, ou estou lembrando? Fonte é o lugar onde o fato mora: o arquivo publicado relido depois de publicar (leitura de volta), a lista contada item a item, o sistema consultado na hora, o documento original. Memória da conversa, resumo de sessão anterior e relato de outra frente não são fonte — são cópia, e cópia envelhece sem avisar. Se não deu para conferir — fonte inacessível, tempo curto, conferência desproporcional ao risco —, a afirmação sai com o rótulo "não conferido" e, quando importar, com o que falta para conferir. O rótulo viaja com o número: quem recebe sabe que não pode decidir como se fosse fato.

**Regra 2 — estado externo enxuto: fato + onde conferir.** O que entra no estado externo é o que uma sessão futura, outra frente ou outra pessoa precisaria saber para não errar de novo: o número-fonte e onde ele é contado, a decisão tomada e por quê, a distinção que muda a conta (revista não entra no total de livros; em andamento não conta como pronto), a coerência que precisa fechar (parcelas somam o total). Cada anotação tem duas partes: o fato e o ponteiro para a fonte onde conferir. Não transcreva o documento inteiro para o estado externo — transcrição vira segunda cópia que diverge da primeira. Anote enxuto para poder anotar sempre: estado externo que custa caro de atualizar é estado externo que fica desatualizado.

**Regra 3 — quem executa atualiza, no mesmo ciclo; paralelismo só com estado comum vivo.** A atualização do estado externo faz parte da tarefa, não é tarefa seguinte: concluir algo e deixar para "atualizar depois" é como o estado externo vira mentira com aparência de verdade. A ordem é: executou, atualizou o estado, aí sim declarou pronto. Para frentes paralelas, a regra é dura porque o modo de falha é silencioso: duas frentes sem estado comum atualizado contam o mesmo item duas vezes, declaram pronto o que a outra desfez e relatam totais que não fecham — e cada uma, isolada, parece certa. Sem estado comum atualizado, uma frente por vez; com estado comum atualizado no mesmo ciclo por todas, o paralelismo volta a ser seguro.

**Regra 4 — rotulagem honesta.** Toda afirmação relevante carrega o seu tipo. **Fato conferido:** lido na fonte, com a fonte apontável. **Inferência:** conclusão tirada de fatos mais pressupostos identificáveis — declare os pressupostos, porque inferência com pressuposto escondido é fato disfarçado. **Proposta:** o que você sugere fazer, que não é fato nem inferência e não ganha autoridade por estar ao lado deles. Confiança proporcional à evidência: amostra pequena, fonte única ou medição indireta pedem linguagem proporcional, não certeza emprestada. E o caso mais comum de desonestidade involuntária: o dado que falta. Completar com o valor mais plausível e seguir como se fosse dado é invenção; o protocolo manda declarar a falta e buscar ou perguntar.

**Regra 5 — correção do dono vira regra na hora.** Correção pontual conserta o caso; regra registrada conserta a classe de casos. Quando o dono corrige — "revista não conta como livro", "catalogado só com etiqueta e prateleira", "lista pública só depois de conferência de outra pessoa" —, quem executa registra a regra no estado externo no mesmo ciclo, com o alcance dela: vale para este projeto, para todos os projetos do mesmo padrão, a partir de quando. Sem o registro, a próxima sessão repete o erro e o dono precisa corrigir de novo — e cada correção repetida é evidência de que o estado externo não está cumprindo o papel dele.

**Regra 6 — verificador independente para o que leva o seu nome.** O critério é o nome: se o resultado sai publicado, enviado ou declarado pronto com o seu nome — ou com o nome da sua organização —, quem verifica não é quem fez. O verificador confere contra a fonte, não contra o relato do executor: relê o publicado, reconta o total, testa o que foi declarado funcionando. O veredito dele é registrado com o que foi conferido e o que ficou fora — amostragem declarada, nunca "conferi tudo" sem ter conferido. Executor e verificador podem ser duas pessoas, pessoa e agente, ou dois agentes em sessões separadas; o que não pode é a mesma cabeça que produziu declarar, sozinha, que está perfeito.

## Entrevista de adaptação

Antes de aplicar o protocolo ao seu trabalho, responda — o agente pergunta, você decide; resposta que você não sabe vira "a definir" registrado, nunca chute:

1. Onde o estado externo vai morar — memória do agente, checklist, arquivo do projeto, planilha de registro? Quem pode ler e quem atualiza?
2. Quais são as fontes de verdade do seu trabalho — os lugares onde número, contagem e status são conferidos por leitura real antes de afirmar?
3. Quais rótulos são obrigatórios nas afirmações (fato conferido, inferência, proposta, não conferido) e qual é a declaração exata quando não houve conferência?
4. Qual é a regra de atualização do estado externo — quem atualiza, em que momento do ciclo, antes de qual declaração de pronto?
5. Qual é a regra de paralelismo — em que condições frentes paralelas são permitidas e o que acontece quando o estado comum não está atualizado?
6. Onde as regras vindas de correção do dono são registradas, e com que alcance (este projeto ou todos do mesmo padrão)?
7. O que exige verificador independente antes de declarar pronto — tudo que se publica com o seu nome, ou uma lista mais específica?
8. Quem pode ser o verificador independente no seu caso (outra pessoa, outro agente, sessão separada) e quais são as exceções permanentes — o que nunca executa sem decisão sua, mesmo como efeito colateral?

Registre as respostas na configuração abaixo. Sem resposta para as perguntas 1 e 2, não há protocolo para aplicar: sem estado externo nomeado e fonte de verdade apontável, "conferir" não tem onde acontecer e "não conferido" vira o rótulo de tudo.

## Configuração de exemplo (placeholders)

```yaml
verificacao:
  onde_estado_externo: "<memória/checklist/arquivo legível, com quem lê>"
  quem_atualiza_estado: "<quem executa, no mesmo ciclo>"
  fontes_de_verdade: "<onde número, contagem e status são conferidos>"
  rotulos_obrigatorios: "<fato conferido / inferência / proposta / não conferido>"
  declaracao_sem_conferencia: "não conferido"
  quando_atualizar_estado: "<no mesmo ciclo, antes de declarar pronto>"
  regra_paralelismo: "<só com estado externo comum atualizado; sem ele, uma frente por vez>"
  onde_regras_registradas: "<onde correção do dono vira regra, e com que alcance>"
  o_que_exige_verificador_independente: "<o que se publica com o próprio nome>"
  quem_verifica_independente: "<outra pessoa ou outro agente, nunca quem executou>"
excecoes_permanentes: "<o que nunca executa sem decisão do dono: gastar, comercial, sensível>"
```

O mesmo contrato, comentado campo a campo, está em [`CONFIG.example.yaml`](CONFIG.example.yaml). Nenhum arquivo executável acompanha este projeto: a configuração é o contrato de adaptação entre você, o agente e quem mais executa — quem a lê é o agente na entrevista e a cada afirmação, e o dono ao corrigir e ao decidir. Preencher campo que nenhum script lê não muda comportamento de script nenhum; muda o do agente e o do dono, e é para isso que ele existe.

## Como funciona tecnicamente

O mecanismo tem três peças. **Fonte antes de afirmação:** toda afirmação numérica ou de status nasce de uma leitura da fonte feita no ciclo em que ela é afirmada, ou nasce rotulada "não conferido". Isso troca a pergunta "o número está certo?" — impossível de responder de cabeça — por "o número foi conferido, onde e quando?", que é respondível e auditável. **Estado externo como memória compartilhada:** o artefato legível guarda fato + onde conferir, decisões, distinções e regras, e é atualizado por quem executa no mesmo ciclo; ele é o que permite a outra sessão, outra frente ou outra pessoa continuar sem reconstruir o contexto da cabeça de ninguém — e é a condição que torna paralelismo seguro. **Separação executor × verificador:** para o que leva o seu nome, o veredito de pronto vem de quem não executou, conferindo contra a fonte; isso quebra o viés mais comum de quem produz, que é reler o que quis escrever em vez do que escreveu.

A medição do protocolo é agregada e simples de manter: contar, num período declarado, quantas afirmações numéricas ou de status foram registradas, quantas nasceram fato conferido, inferência rotulada ou proposta, quantas saíram "não conferido" e foram conferidas depois (e quantas dessas divergiam da fonte), quantas atualizações de estado aconteceram no mesmo ciclo sobre o total de mudanças, e quantas leituras de volta o verificador independente fez antes de cada publicação com nome. Denominador sempre explícito: percentual sem denominador é número sem fonte, exatamente o que o protocolo proíbe. O desenho completo da medição, com contas que precisam fechar, está em [`ANALISE/METODOLOGIA.md`](ANALISE/METODOLOGIA.md).

## Portões de aprovação

- **Afirmação sem conferência:** pode sair, mas só rotulada "não conferido". Afirmação sem conferência e sem rótulo é defeito do protocolo, não atalho — quem recebe decide como se fosse fato.
- **Declarar pronto:** só depois de o estado externo estar atualizado no mesmo ciclo. Pronto declarado com estado desatualizado transfere o erro para a próxima sessão.
- **Frente paralela nova:** só abre com estado externo comum atualizado e regra de quem atualiza o quê. Sem isso, a frente espera — paralelismo sem estado comum é proibido, não desaconselhado.
- **Publicar com o próprio nome:** só depois do veredito do verificador independente, registrado com o que foi conferido e o que ficou fora. Pressa não dispensa; se não há verificador disponível, publica-se declarando que não houve verificação independente, ou não se publica.
- **Exceções permanentes:** gastar qualquer valor, compromisso comercial e assunto sensível nunca executam como efeito colateral de uma conferência ou atualização de estado — são decisão do dono, sempre.

## Exemplo preenchido (fictício)

Biblioteca comunitária fictícia catalogando doações, com uma coordenadora fictícia como dona do trabalho e voluntários catalogando. Relato inicial de cabeça, em 2026-04-06: "240 livros recebidos, 180 catalogados, faltam 60". Pelo protocolo, o relato saiu rotulado **não conferido** — ninguém tinha contado na fonte — e a conferência foi feita no mesmo dia: contagem física das caixas mais leitura da planilha de registro. Fonte conferida: 240 itens físicos, dos quais 12 eram revistas; a coordenadora corrigiu na hora — revista não entra no acervo de livros — e a distinção virou regra registrada no caderno de regras do projeto, no mesmo ciclo. Denominador corrigido: 228 livros. Catalogados conferidos (ficha completa, etiqueta e prateleira): 154. Em andamento: 26. Aguardando: 48. A conta fecha: 154 + 26 + 48 = 228 — e o 180 relatado era exatamente 154 + 26, ou seja, em andamento contado como catalogado. Segunda correção da coordenadora, também registrada como regra: "catalogado" exige etiqueta e prateleira, não só ficha preenchida.

O estado externo da biblioteca fictícia ficou assim, enxuto — fato + onde conferir: planilha de registro com uma linha por livro e coluna de status (onde conferir qualquer contagem), caderno de regras com as distinções e decisões (revista fora do denominador; catalogado = ficha + etiqueta + prateleira; lista pública só após verificador independente) e os números-fonte datados (228 livros em 2026-04-06, conferidos na contagem física). Quem catalogava atualizava a planilha ao fechar cada caixa, no mesmo ciclo, antes de relatar progresso. No sábado seguinte, duas voluntárias quiseram catalogar em paralelo com listas separadas: pelo protocolo, paralelismo só com estado comum atualizado — as duas passaram a registrar na mesma planilha, cada uma com suas caixas nomeadas, e a soma do dia fechou sem item contado duas vezes.

Rotulagem no exemplo: "154 catalogados" era **fato conferido** em 2026-04-06, com fonte apontável. "No ritmo atual, terminamos em três semanas" era **inferência**, com o pressuposto declarado (ritmo de caixas por semana igual ao da primeira semana). "Mutirão no sábado acelera" era **proposta** da coordenadora, não fato. E o relato inicial continuou registrado como o que era: número não conferido que, conferido depois, divergia da fonte.

Três semanas depois, em 2026-04-27, contagem na fonte: 190 catalogados, 14 em andamento, 24 aguardando — 190 + 14 + 24 = 228. Antes de publicar a lista dos 190 títulos com o nome da biblioteca, um voluntário que não tinha catalogado fez a verificação independente: leitura de volta de 38 fichas (20% de 190) contra livro, etiqueta e prateleira, encontrando 2 erros de prateleira, corrigidos e reconferidos 2 de 2. Só depois do veredito registrado a lista saiu. Medição agregada fictícia das três semanas, com denominador: 96 afirmações numéricas ou de status registradas — 71 fato conferido, 17 inferência rotulada e 8 proposta (71 + 17 + 8 = 96); 9 afirmações nasceram "não conferido" e foram conferidas depois, 9 de 9, com 4 divergindo da fonte (depois de conferidas, essas 9 estão dentro dos 71 fatos conferidos: 62 nasceram conferidos + 9 conferidos depois = 71); 57 de 60 mudanças de status atualizaram a planilha no mesmo ciclo (95%), com as 3 atrasadas detectadas e registradas; 3 correções da coordenadora viraram 3 regras registradas. Números fictícios, de caso inventado: o que se copia é o formato da medição, não os valores.

## Erros comuns

- **Afirmar da memória com cara de fato.** O número lembrado fecha a conta e parece certo; sem leitura da fonte, ele é "não conferido" mesmo quando está certo — o rótulo descreve a conferência, não a sorte.
- **Estado externo como transcrição.** Copiar o documento inteiro para a memória ou para o arquivo de registro cria uma segunda cópia que diverge da fonte. Anote fato + onde conferir.
- **Atualizar depois.** "Concluo agora, registro depois" é o caminho pelo qual o estado externo vira mentira com autoridade. Quem executa atualiza no mesmo ciclo, antes de declarar pronto.
- **Paralelismo com estado de cada um.** Duas frentes, cada uma com sua lista, somam totais que não fecham e contam o mesmo item duas vezes. Sem estado comum atualizado, uma frente por vez.
- **Inferência sem pressuposto declarado.** Conclusão apresentada sem os pressupostos é fato disfarçado; quem recebe não tem como discordar do que não vê.
- **Completar dado faltante com o plausível.** O valor inventado entra na conta, a conta fecha e o erro só aparece quando alguém decide com ele. Falta se declara; busca-se ou pergunta-se.
- **Correção que fica na conversa.** O dono corrige, o caso da vez é consertado e a próxima sessão repete. Correção vira regra registrada na hora, com alcance.
- **Executor verificando o próprio trabalho.** Reler o que você mesmo fez é revisão útil, não verificação independente. O que leva o seu nome precisa de outro par de olhos contra a fonte.

## Limites honestos

O protocolo garante conferência e rotulagem, não verdade da fonte: se a fonte está errada — a planilha com status trocado, a contagem física que pulou uma caixa —, o fato "conferido" carrega o erro da fonte com mais autoridade, e só uma conferência de outra natureza (recontagem independente, cruzamento com outra fonte) pega isso. Conferir custa tempo, e conferir tudo com o mesmo rigor é desperdício: o protocolo manda rotular "não conferido" o que não foi conferido, justamente para o rigor ser gasto onde a decisão importa. Estado externo desatualizado engana com autoridade maior que a memória, porque parece registro; por isso a atualização no mesmo ciclo é regra, não recomendação. E verificador independente não é garantia de perfeição: ele confere o que declarou conferir, com amostragem declarada quando houver, e erro fora da amostra passa. Detalhe de cada limite, com caso concreto, mecanismo e mitigação, em [`LIMITACOES.md`](LIMITACOES.md); roteiro para testar a sua adaptação em [`TESTES.md`](TESTES.md).

## Privacidade

O método é público; a sua operação é privada. Estado externo real, números reais, decisões, regras internas e registros de verificação ficam fora de arquivo público — o modelo público traz só placeholders e exemplo fictício declarado. Credencial nunca entra em configuração, registro ou prompt. Exemplo de pessoa ou de operação é fictício, de outra trajetória, e declarado; documento pessoal só aparece mascarado com X, nunca com dígito real nem fictício plausível. Regras completas em [`PRIVACIDADE.md`](PRIVACIDADE.md).

## Critério de pronto e evidência

Uma afirmação está pronta quando: número, contagem ou status veio de leitura real da fonte neste ciclo, ou saiu rotulado "não conferido"; fato, inferência e proposta estão rotulados como o que são, com pressupostos declarados; dado faltante está declarado como falta, não completado; o estado externo foi atualizado por quem executou, no mesmo ciclo, antes da declaração de pronto; correção do dono virou regra registrada com alcance; frentes paralelas, se existirem, compartilham estado externo comum atualizado; e o que se publica com o próprio nome passou por verificador independente, com veredito registrado dizendo o que foi conferido e o que ficou fora. A evidência é o registro acumulado em [`TEMPLATES/registro.md`](TEMPLATES/registro.md) — afirmações com fonte e rótulo, atualizações de estado, regras registradas e vereditos —, não a sensação de que "está tudo conferido". Conferência item a item em [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md).
