# 022 — Protocolo de verificação e estado externo

Método para não afirmar número, contagem, status nem "está feito" a partir da memória — só a partir da fonte conferida por leitura real — e para o que precisa ser lembrado morar em estado externo legível, não na cabeça de quem executa. Dificuldade de adoção: **média** — não exige ferramenta nova, exige disciplina em toda afirmação e em todo fechamento de tarefa, inclusive quando há pressa.

O protocolo tem seis regras: (1) número, contagem, status e "está feito" só se afirmam a partir da fonte conferida por leitura real, nunca da memória ou do contexto; sem conferência, declara-se explicitamente **"não conferido"**. (2) O que precisa ser lembrado — coerências, números-fonte, decisões e distinções — é anotado em estado externo (memória, checklist, arquivo do projeto), de forma enxuta: o fato e onde conferir, não a transcrição de tudo. (3) Estado externo atualizado é obrigação de quem executa: ao concluir ou mudar algo, atualiza-se no mesmo ciclo, antes de declarar pronto; paralelismo sem estado externo comum atualizado é proibido. (4) Honestidade de rotulagem: fato conferido, inferência e proposta apresentados como o que são, com confiança proporcional à evidência, e dado faltante nunca completado com o mais plausível como se fosse fato. (5) Correção do dono vira regra registrada na hora, com alcance, para valer para os casos seguintes do mesmo padrão. (6) Verificador independente antes de declarar pronto o que se publica com o próprio nome — quem faz não verifica o próprio trabalho.

## Como usar

1. Baixe o [`SKILL.md`](SKILL.md) desta pasta e anexe ao seu agente de IA (Muse, Claude Code ou outra). Ele é autossuficiente: traz as seis regras, a entrevista de adaptação, o exemplo preenchido e os limites.
2. Cole a mensagem do [`PROMPT.md`](PROMPT.md) ao lado, trocando cada placeholder `<...>` pelos seus dados: onde o estado externo mora, quais são as fontes de verdade e quem verifica de forma independente.
3. O agente faz a entrevista de adaptação antes de afirmar qualquer número e registra as respostas na configuração (modelo comentado em [`CONFIG.example.yaml`](CONFIG.example.yaml)).
4. A partir daí, toda afirmação numérica ou de status nasce de leitura da fonte ou sai rotulada "não conferido"; toda conclusão atualiza o estado externo no mesmo ciclo, antes do "pronto"; e o que sai com o seu nome passa por verificador independente.
5. Registre afirmações, conferências, regras e vereditos no modelo de [`TEMPLATES/registro.md`](TEMPLATES/registro.md). Sem registro, não há como provar depois o que foi conferido — nem medir se o protocolo está sendo cumprido.

Os arquivos ao lado detalham o mesmo método por ângulo: [`WORKFLOW.md`](WORKFLOW.md) (fluxo com entrada e saída por etapa), [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md) (critério verificável item a item), [`ANALISE/METODOLOGIA.md`](ANALISE/METODOLOGIA.md) (o que medir, com denominador), [`TESTES.md`](TESTES.md) (roteiro executável, distinto de resultado medido), [`LIMITACOES.md`](LIMITACOES.md) (o que o método não promete, com caso concreto) e [`PRIVACIDADE.md`](PRIVACIDADE.md) (o que nunca entra em arquivo público).

## Exemplo de uso completo (fictício)

Uma biblioteca comunitária fictícia cataloga livros doados. O relato inicial de cabeça, em 2026-04-06, dizia "240 livros recebidos, 180 catalogados, faltam 60" — e saiu rotulado **não conferido**, porque ninguém tinha contado na fonte. A conferência no mesmo dia (contagem física das caixas + leitura da planilha de registro) mostrou: 240 itens físicos, dos quais 12 eram revistas. A coordenadora fictícia corrigiu na hora — revista não entra no acervo de livros — e a distinção virou regra registrada no caderno de regras do projeto, no mesmo ciclo. Denominador corrigido: 228 livros, com 154 catalogados conferidos (ficha completa, etiqueta e prateleira), 26 em andamento e 48 aguardando — 154 + 26 + 48 = 228. O 180 relatado era exatamente 154 + 26: em andamento contado como catalogado. Segunda correção registrada como regra: "catalogado" exige etiqueta e prateleira, não só ficha preenchida.

O estado externo ficou enxuto — fato + onde conferir: planilha com uma linha por livro e coluna de status, caderno de regras com distinções e decisões, números-fonte datados. Quem catalogava atualizava a planilha ao fechar cada caixa, no mesmo ciclo, antes de relatar progresso. Quando duas voluntárias quiseram catalogar em paralelo com listas separadas, o protocolo barrou: paralelismo só com estado externo comum atualizado — as duas passaram a registrar na mesma planilha, com caixas nomeadas, e a soma do dia fechou sem item contado duas vezes. A rotulagem separou o que era fato conferido ("154 catalogados", fonte apontável), inferência ("terminamos em três semanas", com o pressuposto de ritmo declarado) e proposta ("mutirão no sábado").

Três semanas depois, em 2026-04-27, a contagem na fonte deu 190 catalogados, 14 em andamento e 24 aguardando — 190 + 14 + 24 = 228. Antes de publicar a lista dos 190 títulos com o nome da biblioteca, um voluntário que não tinha catalogado fez a verificação independente: leitura de volta de 38 fichas (20% de 190) contra livro, etiqueta e prateleira, com 2 erros de prateleira encontrados, corrigidos e reconferidos 2 de 2. Só depois do veredito registrado a lista saiu. Medição agregada fictícia das três semanas, com denominador: 96 afirmações numéricas ou de status registradas (71 fato conferido + 17 inferência rotulada + 8 proposta = 96); 9 nasceram "não conferido" e foram conferidas depois, 9 de 9, com 4 divergindo da fonte (depois de conferidas, dentro dos 71 fatos conferidos: 62 + 9 = 71); 57 de 60 mudanças de status atualizaram a planilha no mesmo ciclo (95%); 3 correções da coordenadora viraram 3 regras registradas. Caso e números fictícios: copia-se o formato, não os valores.

## O que tem dentro desta pasta

| Arquivo | Para que serve |
|---|---|
| [`SKILL.md`](SKILL.md) | O método autossuficiente: seis regras, entrevista, configuração, exemplo, portões e limites |
| [`WORKFLOW.md`](WORKFLOW.md) | O fluxo etapa a etapa, da afirmação à verificação independente |
| [`PROMPT.md`](PROMPT.md) | Mensagem pronta para colar no agente, com placeholders e exemplo preenchido |
| [`CONFIG.example.yaml`](CONFIG.example.yaml) | Configuração comentada, só com placeholders e padrões seguros |
| [`TEMPLATES/registro.md`](TEMPLATES/registro.md) | Modelo de registro de afirmações, conferências, regras e vereditos, com exemplo preenchido |
| [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md) | Critério de pronto verificável, item a item |
| [`ANALISE/METODOLOGIA.md`](ANALISE/METODOLOGIA.md) | O que medir para saber se o protocolo é cumprido, com denominadores |
| [`LIMITACOES.md`](LIMITACOES.md) | O que o método não promete: 6 limites com caso concreto, mecanismo e mitigação |
| [`TESTES.md`](TESTES.md) | Roteiro de 7 testes executáveis, com registro de execuções declarado vazio |
| [`PRIVACIDADE.md`](PRIVACIDADE.md) | A fronteira entre método público e operação privada |

São os 11 arquivos do padrão desta biblioteca (os 10 da tabela mais este README), sem extra: o método é disciplina de afirmação e registro, não traz script — conferência mecânica repetida pode virar script na sua operação, mas o protocolo vale igual com conferência manual registrada.

## Como funciona por dentro (técnico)

O mecanismo tem três peças. **Fonte antes de afirmação:** número, contagem, status e "está feito" nascem de leitura real da fonte no ciclo em que são afirmados, ou nascem rotulados "não conferido" — o que troca a pergunta impossível "o número lembrado está certo?" pela pergunta auditável "foi conferido, onde e quando?". **Estado externo enxuto e vivo:** fato + onde conferir, decisões, distinções e regras num artefato legível, atualizado por quem executa no mesmo ciclo e antes do "pronto"; é ele que permite a outra sessão ou outra frente continuar sem reconstruir contexto, e é a condição que torna paralelismo seguro — sem estado comum atualizado, uma frente por vez. **Separação executor × verificador:** o que se publica com o próprio nome só é declarado pronto depois do veredito de quem não executou, conferindo contra a fonte e declarando o que conferiu e o que ficou fora.

A rotulagem (fato conferido, inferência com pressupostos, proposta, não conferido) é o que impede a fluência do agente — ou da pessoa — de nivelar tudo com a mesma cara de certeza. E a correção do dono virando regra registrada na hora é o que transforma conserto pontual em garantia para os casos seguintes do mesmo padrão: sem registro, cada sessão nova repete o erro e cobra a mesma correção de novo.

## Limites honestos

O protocolo garante conferência e rotulagem, não verdade da fonte: fonte errada produz fato "conferido" errado, com mais autoridade. Conferir custa tempo, e o rótulo "não conferido" existe justamente para gastar rigor onde a decisão importa, não em tudo. Estado externo desatualizado engana com aparência de registro — por isso a atualização no mesmo ciclo é regra dura, e paralelismo sem estado comum atualizado é proibido, não desaconselhado. Verificador independente também não é garantia de perfeição: ele confere o que declarou conferir, e erro fora da amostra declarada passa. Detalhe de cada limite, com caso concreto e mitigação, em [`LIMITACOES.md`](LIMITACOES.md); roteiro para testar a sua adaptação em [`TESTES.md`](TESTES.md).
