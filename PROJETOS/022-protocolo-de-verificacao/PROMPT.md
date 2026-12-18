# PROMPT — Protocolo de verificação e estado externo

Mensagem pronta para colar no seu agente de IA junto com a [`SKILL.md`](SKILL.md) desta pasta. Ela serve para o agente adotar o protocolo no seu trabalho concreto: conferir na fonte antes de afirmar, rotular o que não conferiu, manter o estado externo atualizado no mesmo ciclo e só declarar pronto com o seu nome depois de verificação independente.

## Como usar

1. Anexe a [`SKILL.md`](SKILL.md) ao agente (Muse, Claude Code ou outra IA).
2. Copie o texto da seção "Texto copiável" e troque cada placeholder `<...>` pelos seus dados: onde o estado externo mora, quais são as fontes de verdade, quem verifica de forma independente.
3. Placeholder sem resposta conhecida não se inventa: deixe a pergunta para o agente fazer na entrevista de adaptação, e responda você — ou registre "a definir".
4. O agente deve fazer a entrevista antes de afirmar qualquer número do seu trabalho. Se ele começar afirmando contagem de cabeça, o protocolo já foi furado na primeira linha.

## Placeholders

- `<trabalho>` — o trabalho concreto em que o protocolo vai valer.
- `<onde_estado_externo>` — memória, checklist, arquivo ou planilha onde fato + onde conferir ficam registrados, e quem lê.
- `<quem_atualiza_estado>` — quem atualiza o estado externo ao executar.
- `<fontes_de_verdade>` — onde número, contagem e status são conferidos por leitura real.
- `<rotulos_obrigatorios>` — os rótulos exigidos nas afirmações.
- `<declaracao_sem_conferencia>` — a declaração exata quando não houve conferência; o padrão do método é "não conferido".
- `<regra_paralelismo>` — em que condições frentes paralelas são permitidas.
- `<onde_regras_registradas>` — onde correção do dono vira regra, e com que alcance.
- `<o_que_exige_verificador_independente>` — o que só é declarado pronto após verificação de quem não executou.
- `<quem_verifica_independente>` — quem pode ser o verificador no seu caso.
- `<excecoes_permanentes>` — o que nunca executa sem decisão sua.

## Texto copiável (placeholders)

```text
Anexei a skill "Protocolo de verificação e estado externo". Aplique o
protocolo ao trabalho <trabalho>, seguindo as regras da skill durante
toda a tarefa. Antes de afirmar qualquer número, contagem ou status do
meu trabalho, faça a entrevista de adaptação da skill e registre as
respostas nesta configuração:

verificacao:
  onde_estado_externo: "<onde_estado_externo>"
  quem_atualiza_estado: "<quem_atualiza_estado>"
  fontes_de_verdade: "<fontes_de_verdade>"
  rotulos_obrigatorios: "<rotulos_obrigatorios>"
  declaracao_sem_conferencia: "<declaracao_sem_conferencia>"
  quando_atualizar_estado: "no mesmo ciclo, antes de declarar pronto"
  regra_paralelismo: "<regra_paralelismo>"
  onde_regras_registradas: "<onde_regras_registradas>"
  o_que_exige_verificador_independente: "<o_que_exige_verificador_independente>"
  quem_verifica_independente: "<quem_verifica_independente>"
excecoes_permanentes: "<excecoes_permanentes>"

Regras que valem em toda afirmação:
1. Número, contagem, status e "está feito" só a partir da fonte
   conferida por leitura real neste ciclo — nunca da memória, do
   contexto ou do relato anterior. Sem conferência, declare
   explicitamente "não conferido" junto da afirmação.
2. O que precisa ser lembrado (coerências, números-fonte, decisões,
   distinções) vai para o estado externo, enxuto: fato + onde conferir,
   sem transcrever documento inteiro.
3. Ao concluir ou mudar algo, atualize o estado externo no mesmo ciclo,
   antes de declarar pronto. Paralelismo sem estado externo comum
   atualizado é proibido: sem estado comum vivo, uma frente por vez.
4. Rotule fato conferido, inferência (com pressupostos declarados) e
   proposta como o que são, com confiança proporcional à evidência.
   Dado faltante se declara como falta e se busca ou se pergunta —
   nunca se completa com o mais plausível como se fosse fato.
5. Correção minha vira regra registrada na hora no estado externo, com
   alcance, valendo para os casos seguintes do mesmo padrão.
6. O que se publica com o meu nome só é declarado pronto depois de
   verificador independente — quem não executou — conferir contra a
   fonte e registrar o veredito com o que conferiu e o que ficou fora.
   Você não verifica o próprio trabalho para esse fim.

Se faltar dado para responder a entrevista, pergunte. Não invente
número, fonte, decisão nem resultado de conferência que não aconteceu.
```

## Exemplo preenchido (fictício)

```text
Anexei a skill "Protocolo de verificação e estado externo". Aplique o
protocolo ao trabalho de catalogação das doações da biblioteca
comunitária, seguindo as regras da skill durante toda a tarefa. Antes
de afirmar qualquer número, contagem ou status do meu trabalho, faça a
entrevista de adaptação da skill e registre as respostas nesta
configuração:

verificacao:
  onde_estado_externo: "planilha de registro com uma linha por livro e
    coluna de status, mais caderno de regras do projeto; a equipe lê"
  quem_atualiza_estado: "quem cataloga, ao fechar cada caixa"
  fontes_de_verdade: "contagem física das caixas e planilha de registro;
    prateleira e etiqueta para conferir livro catalogado"
  rotulos_obrigatorios: "fato conferido / inferência / proposta /
    não conferido"
  declaracao_sem_conferencia: "não conferido"
  quando_atualizar_estado: "no mesmo ciclo, antes de declarar pronto"
  regra_paralelismo: "só com a mesma planilha atualizada no mesmo ciclo
    e caixas nomeadas por pessoa; sem isso, uma frente por vez"
  onde_regras_registradas: "caderno de regras do projeto, valendo para
    toda a catalogação a partir do registro"
  o_que_exige_verificador_independente: "lista pública de títulos com o
    nome da biblioteca e qualquer total divulgado fora da equipe"
  quem_verifica_independente: "voluntário que não catalogou o lote
    conferido"
excecoes_permanentes: "gastar, compromisso comercial e assunto sensível
  só com decisão da coordenadora"

Regras que valem em toda afirmação:
1. Número, contagem, status e "está feito" só a partir da fonte
   conferida por leitura real neste ciclo — nunca da memória, do
   contexto ou do relato anterior. Sem conferência, declare
   explicitamente "não conferido" junto da afirmação.
2. O que precisa ser lembrado (coerências, números-fonte, decisões,
   distinções) vai para o estado externo, enxuto: fato + onde conferir,
   sem transcrever documento inteiro.
3. Ao concluir ou mudar algo, atualize o estado externo no mesmo ciclo,
   antes de declarar pronto. Paralelismo sem estado externo comum
   atualizado é proibido: sem estado comum vivo, uma frente por vez.
4. Rotule fato conferido, inferência (com pressupostos declarados) e
   proposta como o que são, com confiança proporcional à evidência.
   Dado faltante se declara como falta e se busca ou se pergunta —
   nunca se completa com o mais plausível como se fosse fato.
5. Correção minha vira regra registrada na hora no estado externo, com
   alcance, valendo para os casos seguintes do mesmo padrão.
6. O que se publica com o meu nome só é declarado pronto depois de
   verificador independente — quem não executou — conferir contra a
   fonte e registrar o veredito com o que conferiu e o que ficou fora.
   Você não verifica o próprio trabalho para esse fim.

Se faltar dado para responder a entrevista, pergunte. Não invente
número, fonte, decisão nem resultado de conferência que não aconteceu.
```

Com esse prompt, o caso fictício andou assim: o relato inicial "240 recebidos, 180 catalogados" saiu rotulado não conferido e foi conferido no mesmo dia — 228 livros no denominador corrigido (12 revistas fora, por regra registrada), 154 catalogados conferidos, 26 em andamento e 48 aguardando, fechando 154 + 26 + 48 = 228. Três semanas depois, 190 catalogados conferidos na fonte, verificação independente com leitura de volta de 38 fichas e 2 erros corrigidos e reconferidos, e só então a lista pública com o nome da biblioteca.

## Limites deste prompt

O prompt instala a disciplina, não a garante: agente pode declarar "conferido" sem ter lido a fonte, e é o registro de afirmações com fonte apontável — mais a verificação independente do que leva o seu nome — que torna a declaração auditável. Prompt também não cria estado externo sozinho: se o lugar nomeado não existe ou ninguém atualiza, a regra 3 vira texto bonito. E nenhum prompt substitui a fonte: onde não há fonte acessível para conferir, a afirmação honesta continua sendo "não conferido". Detalhe em [`LIMITACOES.md`](LIMITACOES.md).
