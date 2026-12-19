# Changelog — Projetos Muse

Histórico de alterações do projeto, em ordem cronológica inversa. Versionamento semântico: MAJOR (mudança incompatível), MINOR (nova funcionalidade), PATCH (correção).

## Como ler este registro

Cada entrada descreve o estado na data dela, não o estado atual: mecanismo, contagem e regra citados numa entrada antiga podem ter sido substituídos depois, e a substituição aparece numa entrada mais nova ou numa nota de correção, sem apagar o registro original. Exemplo de leitura: a entrada do projeto 019, de 2026-12-17, descreve o vigia observando metadados de estado; a entrada de 2026-12-18 abaixo registra a troca para assinatura de conteúdo com espera de estabilidade, que é o mecanismo vigente. Quem quer o estado atual lê a pasta do projeto; quem quer saber quando e por que algo mudou lê este arquivo de cima para baixo.

Dado pessoal e número de operação pessoal não entram aqui: empresa de candidatura, bairro de busca, conta e identificador ficam nos registros privados de quem opera. Quando uma entrada antiga trazia esse tipo de detalhe, ele foi generalizado sem mudar a data nem o fato registrado.

## [Não lançado] — 0.4.0 em desenvolvimento (sem tag/release)

A versão 0.4.0 está registrada nos documentos desde 2026-12-05, mas **não foi lançada**: não há tag `v0.4.0` nem release correspondente, e por decisão de 10/12/2026 nenhuma release será criada nesta fase. Os registros históricos abaixo foram mantidos.

### Projeto 001 e biblioteca 008 — Skill de vagas indica as plataformas (2026-12-18)

- A skill de triagem de vagas passou a **indicar ela mesma as plataformas**, no Brasil e fora, para a pessoa só escolher — antes, a entrevista perguntava "quais portais usar?" do zero, e quem não conhecia os nomes travava na primeira pergunta. Seção nova "Plataformas indicadas — a skill apresenta a lista, você só escolhe" no projeto 001 (`PROJETOS/001-triagem-de-vagas/`, arquivos afetados alinhados no mesmo padrão) e na skill `job_vacancy_triage` da biblioteca 008: no Brasil, Indeed Brasil (agregador geral), LinkedIn, Gupy (ATS, candidatura no site da empresa), Vagas.com, InfoJobs, Catho (assinatura pode limitar), Trabalha Brasil, Emprega Brasil/SINE (público, gov.br), Glassdoor, Jooble (agregador), BNE, Empregos.com.br e os nichos GeekHunter/Revelo/Programathor/Coodesh (tecnologia), Trampos (criativo/comunicação), 99jobs (jovem/estágio) e Remotar (remoto); fora do Brasil, LinkedIn e Indeed globais, Glassdoor, ZipRecruiter e Dice (EUA, Dice é tecnologia), Monster/CareerBuilder (EUA), StepStone (Europa), Reed (Reino Unido), Seek (Austrália/NZ), Naukri (Índia), Wellfound (startups), remotos globais RemoteOK/We Work Remotely/Himalayas/Jobspresso e página de carreiras de empresa via ATS (Greenhouse, Lever, Workday, Ashby, SmartRecruiters), ao lado da fonte comunidade de talentos já existente. A entrevista de adaptação apresenta a lista (Brasil primeiro para busca no Brasil; internacional primeiro para busca fora ou remota), sugere a ordem sequencial e a pessoa só marca, podendo acrescentar fonte própria. Avisos honestos na própria lista: várias plataformas exigem conta/currículo cadastrado, agregador duplica anúncio e a deduplicação trata como uma vaga só, a regra de cada plataforma manda (limite, assinatura e teste mudam sem avisar), bloqueio para só aquela fonte sem tentativa em loop, e marcar tudo gera volume sem aderência. `CONFIG.example.yaml` do projeto 001 ganhou a lista como opções comentadas para descomentar.
- `SKILL-COMPLETA/SKILL.md` teve as entradas 1 (projeto 001) e 17 (`job-vacancy-triage`) regeneradas a partir das SKILL novas, idênticas à origem, sem mudar contagem: continuam 41 entradas (25 projetos + 16 skills da biblioteca 008), 25 projetos, 334 arquivos dentro das pastas de projeto e 49 `SKILL.md` sob `PROJETOS/`.

### Biblioteca 008 — Skill de triagem alinhada à fonte comunidade de talentos (2026-12-18)

- Alinhamento de coerência: a skill `job_vacancy_triage` da biblioteca do projeto 008 (`PROJETOS/008-biblioteca-de-skills/SKILLS/job_vacancy_triage/SKILL.md` e `PROMPT.md` da mesma pasta) ganhou o mesmo método genérico de fonte empresa/comunidade de talentos que o projeto 001 recebeu nesta data — entrevista pergunta empresa cadastrada, alertas por e-mail, site externo de carreiras, domínio oficial dos alertas, posição na ordem e perfil externo de candidato editável ou intocável; chave `comunidades_de_talentos` na configuração e placeholder `<COMUNIDADES_DE_TALENTOS>` no prompt; fonte na sequência uma por vez com os mesmos portões binários; alerta é só ponteiro e a decisão sai da leitura completa do anúncio no site externo de carreiras; deduplicação entre fontes com origens anotadas; só perfil externo de candidato, nunca sistema interno de funcionário ou ex-funcionário; bloqueio ou login expirado para só aquela fonte, sem tentativa em loop; alerta não se responde e link só com domínio oficial conferido, com domínio divergente registrado como suspeito e ignorado sem clique; alerta de vaga e e-mail de recrutador como monitoramentos distintos, com caso concreto da confusão. Exemplo fictício atualizado com a fonte comunidade e aritmética fechada e declarada, sem dado pessoal e com documento só como máscara X.
- `SKILL-COMPLETA/SKILL.md` teve a entrada 17 (`job-vacancy-triage`) regenerada a partir da SKILL nova da biblioteca 008, idêntica à origem, sem mudar a contagem: continuam 41 entradas (25 projetos + 16 skills da biblioteca 008), 25 projetos, 334 arquivos dentro das pastas de projeto e 49 `SKILL.md` sob `PROJETOS/`.

### Projeto 001 — Fonte empresa/comunidade de talentos com alertas (2026-12-18)

- Atualização do projeto `PROJETOS/001-triagem-de-vagas/` para a fonte empresa/comunidade de talentos entrar no método genérico, com 11 arquivos alinhados no mesmo padrão: a entrevista de adaptação pergunta se há empresa ou comunidade de talentos onde a pessoa já é cadastrada e recebe alertas de vagas por e-mail, com site externo de carreiras, domínio oficial dos alertas e posição na ordem; a fonte entra na ordem sequencial única como as outras, uma por vez, com os mesmos portões binários, deduplicação contra as demais fontes e origem registrada no ledger; o alerta por e-mail é só ponteiro e a decisão sai da leitura completa do anúncio no site externo de carreiras, usando só o perfil externo de candidato — nunca sistema interno de funcionário ou ex-funcionário —, com credenciais pelo cofre; bloqueio ou login expirado para só aquela fonte, sem tentativa em loop; alerta de vaga e e-mail de recrutador são dois monitoramentos distintos, sem confundir urgência de prazo com anúncio novo; alerta não se responde e link não se clica sem conferir remetente e domínio contra o oficial registrado, com domínio divergente registrado como suspeito e ignorado. Exemplo fictício único e coerente entre os arquivos, sem empresa real, sem dado pessoal e sem nome de empresa como regra obrigatória — a fonte é placeholder adaptável de quem já é cadastrado em alguma comunidade.
- `SKILL-COMPLETA/SKILL.md` teve a entrada 1 (projeto 001) regenerada a partir da SKILL vigente, sem mudar a contagem: continuam 41 entradas (25 projetos + 16 skills da biblioteca 008), 25 projetos, 334 arquivos dentro das pastas de projeto e 49 `SKILL.md` sob `PROJETOS/`. Descrição do projeto 001 atualizada em `README.md` e `CATÁLOGO.md` para declarar a fonte comunidade de talentos ao lado dos portais, sem contagem fixa de portais.

### Projeto 005 — Publicação cruzada em 3 plataformas (2026-12-18)

- Atualização do projeto `PROJETOS/005-industria-automatica/` para publicação cruzada em Instagram, YouTube Shorts e TikTok, com os 11 arquivos alinhados no mesmo padrão: um pacote exato aprovado (vídeo, capa, legenda, primeiro comentário do dono, contas e rotas) cobre as três plataformas listadas; publicação só por rota oficial nomeada por plataforma — conector oficial ou aplicativo do dono, nunca navegador automatizado onde isso já suspendeu conta; rótulo de IA quando o conteúdo é gerado ou a plataforma exige; primeiro comentário postado pelo dono; medição por plataforma em 24 horas e 7 dias, sem média única e com amostra pequena declarada insuficiente; comercial, reclamação e assunto sensível sempre como decisão do dono; interação genuína só dentro de tetos combinados por dia e por plataforma, parando a qualquer aviso, nunca em massa. Exemplo fictício único e coerente entre os arquivos, de outra área, sem conta real nem biografia; dado proibido em exemplo só como máscara com X.
- `SKILL-COMPLETA/SKILL.md` teve a entrada do projeto 005 regenerada a partir da SKILL vigente, sem mudar a contagem: continuam 41 entradas (25 projetos + 16 skills da biblioteca 008), 25 projetos, 334 arquivos dentro das pastas de projeto e 49 `SKILL.md` sob `PROJETOS/`. Linha de status do projeto 005 atualizada em `README.md`, `CATÁLOGO.md`, `DASHBOARD.md`, `PROJETOS/README.md` e `ÍNDICE.md` para declarar a publicação cruzada nas três plataformas.

### Projeto 025 — Estilo do dono: skill genérica sanitizada (2026-12-18)

- Novo projeto `PROJETOS/025-estilo-do-dono/` no padrão de 11 arquivos, sem extra: método genérico para extrair o estilo de escrita do dono a partir de textos dele fornecidos por ele, com autoria confirmada, e transformar os traços em skill reutilizável sanitizada com placeholders de estilo — tom, estrutura, aberturas, fechamentos, tamanho e ritmo, vocabulário, apresentação de número e o que nunca fazer —, cada traço com evidência contada no corpus e deslize marcado como não aprender; sem dado pessoal nem biografia do dono na skill, exemplo fictício de outra área declarado e documento só como máscara X. Cada texto novo segue a ordem fato, confidencialidade, estilo, portão: afirmação verificável conferida na fonte ou removida, varredura de dado de terceiro e assunto proibido, escrita nos traços registrados e aprovação do dono no início sobre o texto exato; autonomia crescente só após série de testes aprovados com critério declarado antes, para tipo de texto nomeado, com registro de cada publicação, amostragem de revisão e correção classificada voltando para a skill no mesmo ciclo; exceções permanentes de gastar qualquer valor e responder comercial, proposta, preço, negociação, reclamação ou assunto sensível sempre como decisão do dono, com proposta exata preparada e parada antes de enviar ou pagar.
- `SKILL-COMPLETA/SKILL.md` ganhou a entrada do projeto 025: 41 entradas no total (25 projetos + 16 skills da biblioteca 008), com a duplicidade de nome `agente-especificacao` e as 8 cópias agregadas do projeto 017 fora da conta, como declarado no cabeçalho do arquivo. Vitrines atualizadas no mesmo ciclo: `README.md`, `ÍNDICE.md`, `CATÁLOGO.md`, `DASHBOARD.md` e `PROJETOS/README.md` com 25 projetos, 334 arquivos dentro das pastas de projeto e 49 `SKILL.md` sob `PROJETOS/`.

### Projeto 024 — Auditoria de padrão perfeito por lotes (2026-12-18)

- Novo projeto `PROJETOS/024-auditoria-padrao-perfeito/` no padrão de 11 arquivos, sem extra: método para auditar uma coleção inteira — repositório ou biblioteca de projetos, skills, guias ou documentos — contra um padrão perfeito definido (linguagem fácil com exemplo preenchido completo mais linguagem técnica precisa com mecanismo, limites com caso concreto e evidência; genérico adaptável por placeholders, nunca raso), com diagnóstico contado na fonte por script e leitura de amostras representativas declarando o limite da amostragem, fila externa por projeto, arquivo e critério dividida em lotes por tipo e impacto, um lote por vez no mesmo recurso, leitura inteira antes de reescrever, publicação com leitura de volta e verificador independente antes de declarar pronto, reprovação gerando correção só dos reprovados com nova verificação, script contando e conferindo o mecânico e agente julgando qualidade, falha de leitura como novidade nunca como silêncio, CI ou validador conferido após cada lote que toca o caminho vigiado com vermelha pausando e verde só com evidência, estado externo, contagens e vitrines atualizados no mesmo ciclo, candidato novo já nascendo no padrão perfeito e exceções permanentes de gasto, comercial, proposta, sensível, apagar histórico e pasta legada como decisão do dono com proposta exata. Medição agregada genérica de arquivos aprovados sobre o total, lotes fechados e reprovações por tipo, com denominador, ilustrada com exemplo fictício.
- `SKILL-COMPLETA/SKILL.md` ganhou a entrada do projeto 024: 40 entradas no total (24 projetos + 16 skills da biblioteca 008), com a duplicidade de nome `agente-especificacao` e as 8 cópias agregadas do projeto 017 fora da conta, como declarado no cabeçalho do arquivo. Vitrines atualizadas no mesmo ciclo: `README.md`, `ÍNDICE.md`, `CATÁLOGO.md`, `DASHBOARD.md` e `PROJETOS/README.md` com 24 projetos, 323 arquivos dentro das pastas de projeto e 48 `SKILL.md` sob `PROJETOS/`.

### Projeto 023 — Superfície nova entra sozinha e auditoria letra por letra (2026-12-18)

- Novo projeto `PROJETOS/023-superficie-nova-e-auditoria/` no padrão de 11 arquivos, sem extra: método para superfície nova de divulgação ou publicação (página, perfil, artigo, hub, espaço, site, issue) entrar automaticamente, no mesmo ciclo em que é criada e sem o dono precisar lembrar ou pedir, no roteiro de superfícies da auditoria de coerência periódica e no monitoramento recorrente com leitura leve de comentários, estado e números contra a fonte de verdade, com quem cria registrando nos dois lugares antes de declarar pronto; auditor periódico completo letra por letra em todas as superfícies — repositório arquivo por arquivo, cada projeto e skill, redes sociais, artigos, perfis, hubs e filas, espaços internos — conferindo coerência de números e termos e padrão de qualidade de linguagem fácil com exemplo preenchido mais técnica precisa com mecanismo, limites com caso concreto e evidência, genérico adaptável nunca raso, com script contando e conferindo primeiro, agente lendo letra por letra e julgando, amostragem só declarada com o que ficou fora nomeado item a item e superfície só de leitura gerando proposta, não edição; auditoria periódica como rotina de garantia e não fila de espera, com achado fora do ciclo corrigido no mesmo ciclo dentro da autonomia, um item por vez sem colidir com lote em andamento no mesmo recurso, com leitura de volta e aviso; artigo e publicação datada preservados como registro datado, com novidade em publicação nova e exceção consciente registrada; e exceções permanentes de gasto, comercial, proposta, sensível, apagar histórico e superfície só de leitura como decisão do dono, com proposta exata e aviso no mesmo ciclo. Medição agregada genérica de superfícies registradas no mesmo ciclo, divergências corrigidas fora do ciclo e cobertura letra por letra, com denominador, ilustrada com exemplo fictício.
- `SKILL-COMPLETA/SKILL.md` ganhou a entrada do projeto 023: 39 entradas no total (23 projetos + 16 skills da biblioteca 008), com a duplicidade de nome `agente-especificacao` e as 8 cópias agregadas do projeto 017 fora da conta, como declarado no cabeçalho do arquivo. Vitrines atualizadas no mesmo ciclo: `README.md`, `ÍNDICE.md`, `CATÁLOGO.md`, `DASHBOARD.md` e `PROJETOS/README.md` com 23 projetos, 312 arquivos dentro das pastas de projeto e 47 `SKILL.md` sob `PROJETOS/`.

### Projeto 022 — Protocolo de verificação e estado externo (2026-12-18)

- Novo projeto `PROJETOS/022-protocolo-de-verificacao/` no padrão de 11 arquivos, sem extra: protocolo para não afirmar número, contagem, status nem "está feito" a partir da memória — só a partir da fonte conferida por leitura real, declarando explicitamente "não conferido" quando não houve conferência; o que precisa ser lembrado (coerências, números-fonte, decisões, distinções) anotado em estado externo enxuto, fato + onde conferir; estado externo atualizado por quem executa, no mesmo ciclo e antes de declarar pronto, com paralelismo sem estado externo comum atualizado proibido; honestidade de rotulagem entre fato conferido, inferência e proposta, sem completar dado faltante com o mais plausível como fato; correção do dono virando regra registrada na hora, com alcance; e verificador independente antes de declarar pronto o que se publica com o próprio nome — quem faz não verifica o próprio trabalho. Medição agregada genérica de afirmações, conferências e leituras de volta, com denominador, ilustrada com exemplo fictício.
- `SKILL-COMPLETA/SKILL.md` ganhou a entrada do projeto 022: 38 entradas no total (22 projetos + 16 skills da biblioteca 008), com a duplicidade de nome `agente-especificacao` e as 8 cópias agregadas do projeto 017 fora da conta, como declarado no cabeçalho do arquivo. Vitrines atualizadas no mesmo ciclo: `README.md`, `ÍNDICE.md`, `CATÁLOGO.md`, `DASHBOARD.md` e `PROJETOS/README.md` com 22 projetos, 301 arquivos dentro das pastas de projeto e 46 `SKILL.md` sob `PROJETOS/`.

### Projeto 021 — Sobrecarga de coordenação: escada de correção (2026-12-18)

- Novo projeto `PROJETOS/021-sobrecarga-de-coordenacao/` no padrão de 11 arquivos, sem extra: método para detectar sobrecarga de coordenação por sinais observáveis — critério de pronto afrouxando, "passou" sem leitura de volta, número copiado em vez de contado na fonte e frentes abertas demais no mesmo recurso — e corrigir por uma escada de seis degraus, um de cada vez e só subindo se o anterior não resolver: externalizar o estado num artefato legível, limitar o trabalho em andamento a uma frente por vez no mesmo recurso, congelar escopo novo na fila, automatizar o mecânico com script ou validador, dividir a coordenação por subdomínio só se persistir e escalar a decisão de prioridade ao dono com o estado da fila como evidência. Correção sempre avisada ao dono, nunca silenciosa.
- `SKILL-COMPLETA/SKILL.md` ganhou a entrada do projeto 021: 37 entradas no total (21 projetos + 16 skills da biblioteca 008), com a duplicidade de nome `agente-especificacao` e as 8 cópias agregadas do projeto 017 fora da conta, como declarado no cabeçalho do arquivo. Vitrines atualizadas no mesmo ciclo: `README.md`, `ÍNDICE.md`, `CATÁLOGO.md`, `DASHBOARD.md` e `PROJETOS/README.md` com 21 projetos, 290 arquivos dentro das pastas de projeto e 45 `SKILL.md` sob `PROJETOS/`.

### Projeto 020 — Script na frente, agente supervisiona (2026-12-18)

- Novo projeto `PROJETOS/020-script-na-frente-agente-supervisiona/` no padrão de 11 arquivos, mais script modelo comentado declarado como extra (`TEMPLATES/coleta-modelo.py`, com modo seco e autoteste sobre dados fictícios): desenho de monitoramento em que um script local coleta e compara superfícies por regra fixa e fica em silêncio sem novidade, com zero tokens de modelo na passagem; novidade, divergência ou falha de leitura acordam o agente com o fato coletado; o script nunca decide significado, superfície nova entra na coleta no mesmo ciclo em que é criada e o agente audita os scripts periodicamente.
- `SKILL-COMPLETA/SKILL.md` ganhou a entrada do projeto 020: 36 entradas no total (20 projetos + 16 skills da biblioteca 008), com a duplicidade de nome `agente-especificacao` e as 8 cópias agregadas do projeto 017 fora da conta, como declarado no cabeçalho do arquivo. Vitrines atualizadas no mesmo ciclo: `README.md`, `ÍNDICE.md`, `CATÁLOGO.md`, `DASHBOARD.md` e `PROJETOS/README.md` com 20 projetos, 279 arquivos dentro das pastas de projeto e 44 `SKILL.md` sob `PROJETOS/`.

### Remoção da pasta legada `AUTOMAÇÕES/` (2026-12-18)

- A pasta legada `AUTOMAÇÕES/` (46 arquivos) foi removida da árvore atual depois da migração sanitizada do que tinha valor futuro para os projetos numerados: código parametrizado por configuração de exemplo, testes com dados fictícios, dados de exemplo e documentação dos arquivos novos em `PROJETOS/001-triagem-de-vagas/` e `PROJETOS/002-monitoramento-de-imoveis/` (commit de migração `60fa88e`). Os registros de operação com dados reais — ledgers, dashboards e análises sobre dados reais — não migraram.
- Antes da remoção, a CI foi conferida verde já no endereço novo: execução #92 do GitHub Actions no commit `eebacaf`, com o workflow de validação apontando para os scripts dos projetos 001 e 002 em `PROJETOS/` e mantendo a validação da estrutura de `PROJETOS/`.
- A medição real agregada e datada continua publicada nos projetos numerados (README e `scripts/README.md` de 001 e 002): contagens, taxas com denominador explícito, períodos e volumes, sem o dado específico de cada registro.
- Um backup privado integral da pasta legada, fora deste repositório, foi feito e conferido arquivo a arquivo (46/46) antes de qualquer remoção.
- O histórico de commits foi preservado, sem reescrita: o conteúdo removido continua acessível nos commits antigos e em cópias já baixadas. A remoção tira a pasta da árvore atual, da busca de código no HEAD e do clone novo; não apaga o passado. Links para arquivos da pasta legada no HEAD passam a responder 404; links para commits antigos continuam vivos.
- Esta entrada substitui, para o estado atual, a nota da padronização logo abaixo que registrava a decisão sobre a pasta legada como pendente; as notas históricas deste arquivo foram mantidas sem reescrita.

### Padronização completa da documentação (2026-12-18)

- Todos os arquivos dos 19 projetos foram elevados, lote a lote com verificação independente nos lotes fechados até esta entrada (a elevação das vitrines e pastas de apoio registrada abaixo aguarda a verificação independente do lote dela), ao mesmo padrão: linguagem fácil (o que é, para que serve, como usar, exemplo preenchido fictício declarado) e linguagem técnica (mecanismo, limites com caso concreto, evidência), com placeholders para qualquer pessoa adaptar e sem dado pessoal nem biografia nos exemplos. Entraram nesse trabalho registros, skills, limitações, testes, privacidade, configurações de exemplo, READMEs, as 16 skills da biblioteca 008, as 8 skills agregadas do projeto 017, workflows, prompts, checklists e análises.
- Projeto 019: o mecanismo vigente do vigia é assinatura sha256 do conteúdo com debounce de estabilidade (hash igual em duas passagens), não mais data de modificação e tamanho, que ficaram registrados só como o furo que a troca corrige — troca de conteúdo com mesmo tamanho dentro do mesmo segundo passava despercebida. O limite de evento literal sem serviço residente continua declarado no projeto.
- `SKILL-COMPLETA/SKILL.md` regenerada a partir das skills vigentes: 35 entradas (19 projetos + 16 skills da biblioteca 008), com a duplicidade de nome `agente-especificacao` declarada (biblioteca 008 e projeto 012) e as 8 cópias agregadas do projeto 017 fora da conta, porque repetem nomes e método de 8 skills da biblioteca.
- Vitrines (README principal, ÍNDICE, CATÁLOGO, DASHBOARD e PROJETOS/README) e pastas de apoio (CONECTORES, GUIAS, MODELOS, PADRÕES) elevadas ao mesmo padrão, com contagens conferidas na árvore: 19 projetos, 16 skills da biblioteca, 35 entradas na SKILL-COMPLETA e 254 arquivos dentro das pastas de projeto.
- A pasta legada `AUTOMAÇÕES/` não foi apagada nem reescrita nesta padronização; qualquer decisão sobre ela continua pendente de decisão expressa do responsável.
- Notas históricas deste arquivo generalizadas na mesma data: as contagens de operação pessoal das entradas antigas (triagem de vagas e pesquisa de imóveis) foram substituídas pela descrição do fato registrado, sem mudar datas nem apagar o que mudou, para o arquivo cumprir a regra declarada na abertura; os números vivos ficam nos registros de quem opera.

### Projeto 019 — Vigia de estado, o vidro no vértice do L (2026-12-17)

- Novo projeto `PROJETOS/019-vigia-de-estado/` no padrão de 11 arquivos: vigia local que observa só metadados de estado (data de modificação + tamanho) e acorda o agente quando a pessoa age numa tela (autorizar, aprovar, responder formulário, mudar status), com reivindicação anti-duplicação, progressão visível, cooldown entre despertares e script modelo genérico comentado em português, só com placeholders.
- `SKILL-COMPLETA/SKILL.md` ganhou a entrada do projeto 019: 35 entradas no total (19 projetos + 16 skills da biblioteca 008). Vitrines atualizadas: `README.md`, `ÍNDICE.md`, `CATÁLOGO.md`, `DASHBOARD.md` e `PROJETOS/README.md` com 19 projetos.

### Projeto 018 — Checklist por projeto grande (2026-12-17)

- Novo projeto `PROJETOS/018-checklist-por-projeto/` no padrão de 11 arquivos: painel por projeto grande derivado do plano completo, com colunas Feito, Fazer agora (dono clica para autorizar), Rotina e Não mexer ainda com razão resumida, custo estimado por item e barra de progresso até a taxa de manutenção.
- `SKILL-COMPLETA/SKILL.md` ganhou a entrada do projeto 018: 34 entradas no total (18 projetos + 16 skills da biblioteca 008). Vitrines atualizadas: `README.md`, `ÍNDICE.md`, `CATÁLOGO.md`, `DASHBOARD.md` e `PROJETOS/README.md` com 18 projetos.

### SKILL-COMPLETA completa e varredura de consistência (2026-12-16)

- `SKILL-COMPLETA/SKILL.md` regenerada com os projetos 011–017: 33 entradas no total (17 projetos + 16 skills da biblioteca 008), mantido o critério de incluir projeto e versão da biblioteca quando ambos existem.
- Varredura de consistência nas vitrines: `CATÁLOGO.md`, `ÍNDICE.md` e `DASHBOARD.md` ganharam os projetos 011–017 e as contagens corrigidas; `README.md` e `ÍNDICE.md` passaram a declarar as 33 skills da SKILL-COMPLETA, sem a limitação de cobertura anterior.

### CI de PROJETOS ativa — ampliação aplicada pela interface web (2026-12-15)

- A ampliação de `.github/workflows/validate.yml` para incluir `PROJETOS/**` e `scripts/validar_projetos.py` nos `paths` de `push` e `pull_request` e o passo `python3 scripts/validar_projetos.py --check`, mantendo intactos os passos das Automações 001 e 002, foi tentada em 2026-12-15 e recusada pela integração do GitHub com erro 403 (sem permissão para workflows). A ampliação foi então aplicada pela interface web do GitHub (commits `43e81fa`, `686cc99` e `7e3a463`); as execuções #37 e #38 do GitHub Actions falharam por indentação YAML do novo passo e foram corrigidas em seguida. A CI de `PROJETOS` está ativa, com evidência na [execução #39](https://github.com/GabrielBranquinho/projetos-muse/actions/runs/49457460547), que passou incluindo o passo "Validar estrutura de PROJETOS" com saída OK (10 projetos, 128 arquivos, 26 `SKILL.md`, 83 links internos). Detalhes em `PROJETOS/README.md`, seção "Validação da estrutura".

### Validador de PROJETOS (2026-12-15)

- Publicado `scripts/validar_projetos.py` (somente biblioteca padrão): confere os 11 arquivos do padrão em cada `PROJETOS/NNN-*/`, frontmatter com `name` e `description` em todo `SKILL.md` sob `PROJETOS/`, links internos relativos existentes e ausência de padrões proibidos óbvios (CPF formatado, telefone brasileiro formatado, caminho local absoluto ou de workspace pessoal). Execução local registrada em `PROJETOS/README.md`: 10 projetos, 128 arquivos, 26 `SKILL.md`, 83 links internos, sem falhas. A ampliação da CI para `PROJETOS/**` e sua evidência de execução no GitHub Actions estão registradas na entrada própria acima.

### Biblioteca de skills completa — 16 skills individuais (2026-12-15)

- As 16 skills próprias foram publicadas como arquivos individuais baixáveis e sanitizados em `PROJETOS/008-biblioteca-de-skills/SKILLS/<nome>/SKILL.md`, com catálogo em `PROJETOS/008-biblioteca-de-skills/CATALOGO.md`. Cada arquivo tem frontmatter, quando usar/não usar, perguntas de adaptação, o método real da skill generalizado e limites honestos, sem dado pessoal, caminho local, conta ou regra privada do ambiente do autor.

### Migração projetos-muse — 010 Currículos e perfis profissionais (template anonimizado) (2026-12-15)

- Repositório renomeado de `automacoes-muse` para `projetos-muse` (URL antiga redireciona) e projeto 010 publicado em `PROJETOS/010-curriculos-e-perfis/` com `SKILL.md` autossuficiente, workflow, prompt, configuração, templates, checklists, análise, testes, limitações e privacidade. Migração aditiva: `AUTOMAÇÕES/` permanece como legado histórico e código executável.

### Migração projetos-muse — 009 Organização dos salvos do Instagram (2026-12-15)

- Repositório renomeado de `automacoes-muse` para `projetos-muse` (URL antiga redireciona) e projeto 009 publicado em `PROJETOS/009-salvos-do-instagram/` com `SKILL.md` autossuficiente, workflow, prompt, configuração, templates, checklists, análise, testes, limitações e privacidade. Migração aditiva: `AUTOMAÇÕES/` permanece como legado histórico e código executável.

### Migração projetos-muse — 008 Biblioteca de skills próprias (2026-12-15)

- Repositório renomeado de `automacoes-muse` para `projetos-muse` (URL antiga redireciona) e projeto 008 publicado em `PROJETOS/008-biblioteca-de-skills/` com `SKILL.md` autossuficiente, workflow, prompt, configuração, templates, checklists, análise, testes, limitações e privacidade. Migração aditiva: `AUTOMAÇÕES/` permanece como legado histórico e código executável.

### Migração projetos-muse — 007 Sistema operacional do agente (2026-12-15)

- Repositório renomeado de `automacoes-muse` para `projetos-muse` (URL antiga redireciona) e projeto 007 publicado em `PROJETOS/007-sistema-operacional-do-agente/` com `SKILL.md` autossuficiente, workflow, prompt, configuração, templates, checklists, análise, testes, limitações e privacidade. Migração aditiva: `AUTOMAÇÕES/` permanece como legado histórico e código executável.

### Migração projetos-muse — 006 Inventário de skills, ferramentas e plugins (2026-12-15)

- Repositório renomeado de `automacoes-muse` para `projetos-muse` (URL antiga redireciona) e projeto 006 publicado em `PROJETOS/006-inventario-de-skills/` com `SKILL.md` autossuficiente, workflow, prompt, configuração, templates, checklists, análise, testes, limitações e privacidade. Migração aditiva: `AUTOMAÇÕES/` permanece como legado histórico e código executável.

### Migração projetos-muse — 005 Marca de conteúdo sem aparecer na câmera (2026-12-15)

- Repositório renomeado de `automacoes-muse` para `projetos-muse` (URL antiga redireciona) e projeto 005 publicado em `PROJETOS/005-industria-automatica/` com `SKILL.md` autossuficiente, workflow, prompt, configuração, templates, checklists, análise, testes, limitações e privacidade. Migração aditiva: `AUTOMAÇÕES/` permanece como legado histórico e código executável.

### Migração projetos-muse — 004 Central de Monitoramento (2026-12-15)

- Repositório renomeado de `automacoes-muse` para `projetos-muse` (URL antiga redireciona) e projeto 004 publicado em `PROJETOS/004-central-de-monitoramento/` com `SKILL.md` autossuficiente, workflow, prompt, configuração, templates, checklists, análise, testes, limitações e privacidade. Migração aditiva: `AUTOMAÇÕES/` permanece como legado histórico e código executável.

### Migração projetos-muse — 003 Concursos públicos + superplano de estudos (2026-12-15)

- Repositório renomeado de `automacoes-muse` para `projetos-muse` (URL antiga redireciona) e projeto 003 publicado em `PROJETOS/003-concursos-e-superplano/` com `SKILL.md` autossuficiente, workflow, prompt, configuração, templates, checklists, análise, testes, limitações e privacidade. Migração aditiva: `AUTOMAÇÕES/` permanece como legado histórico e código executável.

### Migração projetos-muse — 002 Monitoramento de imóveis (2026-12-15)

- Repositório renomeado de `automacoes-muse` para `projetos-muse` (URL antiga redireciona) e projeto 002 publicado em `PROJETOS/002-monitoramento-de-imoveis/` com `SKILL.md` autossuficiente, workflow, prompt, configuração, templates, checklists, análise, testes, limitações e privacidade. Migração aditiva: `AUTOMAÇÕES/` permanece como legado histórico e código executável.

### Migração projetos-muse — 001 Triagem agêntica de vagas (2026-12-15)

- Repositório renomeado de `automacoes-muse` para `projetos-muse` (URL antiga redireciona) e projeto 001 publicado em `PROJETOS/001-triagem-de-vagas/` com `SKILL.md` autossuficiente, workflow, prompt, configuração, templates, checklists, análise, testes, limitações e privacidade. Migração aditiva: `AUTOMAÇÕES/` permanece como legado histórico e código executável.

### Fase D — 2026-12-10

- `CONTRIBUTING.md` alinhado à regra vigente de autorização (autonomia total desde 05/12/2026, exceção: pasta pessoal do Drive indicada pelo responsável), removendo a contradição com o `README.md`.
- README raiz ganhou a seção "Verificar em 5 minutos" com os comandos `--check` reais dos scripts e o aviso de que coleta de vagas e candidatura são agênticas e externas ao repositório.
- CI `.github/workflows/validate.yml`: a ampliação para cobrir também a Automação 002 (`validar_imoveis.py --check`), `gerar_graficos.py --check` e os testes unittest da 001 foi preparada e validada localmente, mas **não foi aplicada**: a escrita foi recusada com erro 403 da integração do GitHub (sem permissão para workflows). O workflow vigente continua cobrindo somente a 001 (`pontuacao.py --check` e `gerar_dashboard.py --check`), e o comentário de cabeçalho desatualizado permanece até a escrita ser possível. A execução no GitHub Actions não foi afirmada sem evidência verificável pelas ferramentas disponíveis.
- Testes unittest (somente biblioteca padrão) adicionados em `AUTOMAÇÕES/AUTOMACAO_001/scripts/test_pontuacao.py`, com execução registrada em `AUTOMAÇÕES/AUTOMACAO_001/TESTES.md`.
- Caminhos locais absolutos removidos de documentos e do cabeçalho de dados, substituídos por caminhos relativos do repositório ou pela indicação de fonte externa não versionada.

### Notas de correção (sem apagar o registro histórico)

- Correção de 10/12/2026 (rodada posterior à Fase D acima): a ampliação da CI registrada acima como "não foi aplicada" **foi aplicada em 10/12/2026** (commit `b7b00fd`, "ci: ampliar validação para 001 e 002"), cobrindo paths da 001 e da 002, `gerar_graficos.py --check`, testes unittest da 001 e `validar_imoveis.py --check`, com o comentário de cabeçalho atualizado (sem as contagens antigas citadas na nota abaixo). O registro do bloqueio 403 acima fica como histórico do momento em que foi escrito. A execução no GitHub Actions não foi afirmada sem evidência verificável pelas ferramentas disponíveis.
- Correção de 10/12/2026 sobre a v0.3.1: a entrada de 0.3.0 abaixo registra "decisão pendente sobre mover a tag ou criar v0.3.1". A release `v0.3.1` **existe desde 05/12/2026**; a decisão não está mais pendente. Nenhuma release ou tag nova foi criada nesta rodada, e a entrada histórica de 0.3.0 foi preservada como escrita.
- Números em tempo presente de `GUIAS/COMO_REPRODUZIR_TRIAGEM.md` e `AUTOMAÇÕES/AUTOMACAO_001/IMPLEMENTAÇÃO.md` alinhados em 10/12/2026 ao corte de 2026-12-09, 20h04 (contagens de operação da época generalizadas aqui, conforme a regra de abertura deste arquivo; os valores vigentes ficam no ledger/dashboard gerado, fora da vitrine). Unicidade (D3): linhas do ledger sem jk identificadas, parte com jk recuperado em 2026-12-07 e o restante documentado sem jk — correção evidenciada também na issue #4, mantida aberta.
- `faixa(100)` em `pontuacao.py` retornava o rótulo "90-99", que exclui a própria nota máxima; corrigido para a faixa de topo "90-100" (90–100), com teste unittest cobrindo 90, 99 e 100. Sem alteração de pontuação, classificação, contagens do `--check` ou de `ESPERADO` (baseline da validação congelado até a revisão de 12/12/2026).
- Literal em formato de CPF removido de comentário em `AUTOMAÇÕES/AUTOMACAO_002/scripts/validar_imoveis.py` (o padrão regex de bloqueio foi mantido; a mensagem de erro não imprime mais o valor encontrado). O valor removido não é reproduzido aqui.
- Limitação conhecida: mensagem de commit antigo imprecisa não é corrigível sem reescrever o histórico, o que está fora do escopo autorizado; fica registrada como limitação, sem reescrita.

- O registro de 0.3.0 abaixo descreve o workflow como "versão simplificada, sem a etapa de verificação de existência dos arquivos obrigatórios". Correção: o arquivo `.github/workflows/validate.yml` presente no repositório **tem** essa etapa (verificação dos arquivos obrigatórios da 001); o `ÍNDICE.md` foi corrigido no mesmo sentido em 10/12/2026.
- O comentário de cabeçalho do workflow cita números antigos do ledger (contagens de operação generalizadas aqui, conforme a regra de abertura). A correção foi preparada em 10/12/2026 (não fixar contagens que envelhecem; os valores vigentes são os de `ESPERADO` em `pontuacao.py`), mas não pôde ser aplicada pelo erro 403 descrito acima — o comentário desatualizado segue no arquivo.
- Correção de 11/12/2026 (consolidação diária 20h04) sobre o item acima: o comentário desatualizado do cabeçalho do workflow **não segue mais no arquivo** — a ampliação foi aplicada em 10/12/2026 (commit `b7b00fd`, workflow atual cobrindo 001+002) e o cabeçalho vigente não cita mais os números antigos do ledger. O registro original acima é mantido como histórico.

## [0.4.0] — 2026-12-05

### Adicionado

- Automação 002 — Monitoramento de imóveis — aluguel e compra na região configurada: monitoramento semanal de aluguéis até um teto de custo total mensal e de compra sem teto de preço (apartamentos, casas e terrenos) nos bairros configurados. Documentação em `AUTOMAÇÕES/AUTOMACAO_002/`.
- Pesquisa inicial de 05/12/2026 registrada em `AUTOMAÇÕES/AUTOMACAO_002/dados/imoveis.md`: achados de aluguel dentro do teto e de compra por categoria (apartamentos, casas e terrenos), todos com preço, bairro, link e data — contagens de operação generalizadas aqui, conforme a regra de abertura; nenhum valor inventado; dado ausente registrado como "não informado".
- Script de validação `AUTOMAÇÕES/AUTOMACAO_002/scripts/validar_imoveis.py` (Python 3.12, somente biblioteca padrão): confere contagens por categoria, preço e link em cada achado e ausência de valores bloqueados. Executado de verdade em 2026-12-05, exit 0, com as contagens por categoria conferidas contra o arquivo de dados (generalizadas aqui); saída registrada em `TESTES.md`.
- Configuração da Automação 002 em `config.yaml` (região, teto de aluguel, categorias de compra, portais, frequência semanal, Space slug, cron) e `requirements.txt` (só biblioteca padrão Python 3.12).
- `DASHBOARD.md` e `ANALISE/RESULTADOS.md` da Automação 002 com o snapshot e as faixas da pesquisa inicial, incluindo financiamento (MCMV Faixas 1–4, Caixa SBPE) e custos de fechamento (~4%–6%, ITBI 3%).
- Página Space criada em 05/12/2026 (5 abas: Aluguel, Comprar apartamento, Comprar casa, Comprar terreno, Financiamento e custos), com filtros de preço e de proximidade.

### Corrigido

- README geral: quantidade de automações 1 → 2, categorias e última atualização 2026-12-05.
- `CATÁLOGO.md`: linha da Automação 002 adicionada; versão do repositório 0.3.0 → 0.4.0.
- `DASHBOARD.md` do repositório: totais atualizados (2 automações; Automação agêntica: 1, Monitoramento: 1).


## [0.3.0] — 2026-12-05

### Adicionado

- Código real e executável da Automação 001 em `AUTOMAÇÕES/AUTOMACAO_001/scripts/`: pontuação 0–100 com os critérios da ficha, dedup por jk, leitura do ledger e geração do `DASHBOARD.md` a partir dos dados (`gerar_dashboard.py`), e gráficos em SVG (`gerar_graficos.py`). Testado de verdade; ver `TESTES.md`.
- Configuração da Automação 001 em `config.yaml` (fonte, região, piso, corte, currículos) e `requirements.txt` (só biblioteca padrão Python 3.12).
- Workflow de validação em `.github/workflows/validate.yml`: valida os arquivos .md da 001 e roda os scripts em modo verificação. Criado no repositório em 2026-12-05 (commit c1cbbf4, via GitHub web, após a integração do GitHub recusar a criação por erro 403). Versão simplificada, sem a etapa de verificação de existência dos arquivos obrigatórios; o arquivo preparado com essa etapa era mantido fora do repositório (caminho local removido em 10/12/2026; ver nota de correção acima). Documentado em `AUTOMAÇÕES/AUTOMACAO_001/IMPLEMENTAÇÃO.md`.
- Gráficos reais em `AUTOMAÇÕES/AUTOMACAO_001/IMAGENS/`: distribuição de notas, funil e linha temporal, gerados a partir do ledger.
- Pasta `ANALISE/` da Automação 001 (Fase 1 Diagnóstico) e `DASHBOARD.md` por automação.
- Issues no GitHub para os erros E1, E2 e E3 e para o backlog P1.
- Tag `v0.3.0` e release: criadas em 2026-12-05 às 12h55 pelo GitHub web (release marcada como Latest). A tag aponta para o commit 2dfc2caa; o commit do workflow (c1cbbf4) ficou fora da tag — decisão pendente sobre mover a tag ou criar v0.3.1. O corpo da release ainda diz que o workflow está pendente, porque a release foi publicada antes dele.
- Conteúdo real mínimo em `PROJETOS/`, `CONECTORES/`, `MODELOS/`, `GUIAS/` e `PADRÕES/` (antes só READMEs vazios ou genéricos).

### Corrigido

- README geral: quantidade de automações 0 → 1, categorias e última atualização 2026-12-05.
- Regra de autorização no README geral: substituída pela regra vigente (autonomia total, exceto a pasta pessoal do Drive indicada pelo responsável).
- Limite de 3 candidaturas por dia removido em 5 de dezembro de 2026: nota 80+ inscreve, sem limite diário, até a contratação. A menção ao limite em `0.2.0` fica como registro histórico da regra então vigente.
- `PROMPT.md` da Automação 001: nome completo removido (privacidade) e limite diário atualizado.
- Divergências D1, D2 e D4: D1 (tarefa de candidatura desatualizada no Notion) corrigido — tarefa em andamento, enviada, etapa inicial registrada; D2 (pré-monitoramento só no ledger) — linhas registradas na aba VAGAS; D4 (versão "rascunho" na aba EXECUÇÕES) — corrigida para 1.0.0. D3 (unicidade) segue NÃO VERIFICÁVEL: colunas de jk/CV/motivo/decisão adicionadas à aba VAGAS, mas as linhas antigas sem jk seguem sem prova de unicidade.

## [0.2.0] — 2026-12-05

### Adicionado

- Automação 001 — Triagem agêntica de vagas industriais: triagem no Indeed com pontuação de 0 a 100, auto-candidatura para nota 80 ou mais (máximo 3 por dia), monitoramento a cada 6 horas e acompanhamento da etapa do processo seletivo. Documentação em `AUTOMAÇÕES/AUTOMACAO_001/`.
- Primeira candidatura enviada em 2026-12-05, registrada no ledger da automação (empresa, cargo e nota ficam no registro operacional, não na vitrine).
- Validação de 1 semana somente no Indeed, até 12 de dezembro de 2026.

## [0.1.0] — 2026-12-03

### Adicionado

- Estrutura inicial do repositório: README, CATÁLOGO, DASHBOARD, CHANGELOG, ÍNDICE, SECURITY, CONTRIBUTING, .gitignore, modelos, guias, padrões e pastas de automações, projetos e conectores.
- Licença MIT.

## 2026-12-18 — Reorganização: fusão 006+008, pontes na biblioteca, títulos explícitos e contagens

- **Fusão 006+008:** o projeto 008 absorveu o inventário e passou a se chamar "Biblioteca e inventário de skills, ferramentas e plugins" (fontes, origem, permissão de edição, refresh com diferença, item removido e "listar não autoriza" fundidos em README, SKILL, WORKFLOW, CATALOGO, CONFIG e demais arquivos do 008). O 006 virou pasta-ponte só com README de redirecionamento; os outros 10 arquivos dele foram removidos. Pastas e ids não foram renomeados.
- **Biblioteca 008:** 3 skills integrais (`agente_codigo_opencode`, `marketing_conteudo`, `produzir_video_dinamico`) e 13 pontes curtas para a fonte única (012, 017 ×8, 014 ×2, 001/auto-apply-jobs-agent e 002), com destino, motivo e data no catálogo; regras exclusivas das cópias foram incorporadas aos destinos antes de pontear e os 13 `PROMPT.md` duplicados foram removidos. Conjunto de redes sociais com fronteiras declaradas no catálogo (005, 009, 014, 017, 025).
- **Títulos explícitos de exibição** (sem renomear pasta/id) nos projetos 002, 003, 005, 007, 008, 009, 010, 012, 014, 016, 017, 018 e 024; o 007 deixou explícito que é coordenação do agente, não estilo/mensagem, referenciando 012/021/022/025; a skill do 018 foi elevada ao padrão completo dos demais.
- **Validador:** exceção declarada para a pasta-ponte 006 e links internos das vitrines da raiz (README, CATÁLOGO, ÍNDICE, DASHBOARD, PROJETOS/README e SKILL-COMPLETA/PROMPT) passam a ser conferidos, sem enfraquecer as regras existentes.
- **SKILL-COMPLETA regenerada:** 27 entradas integrais (24 projetos ativos + 3 skills integrais) + apêndice das 13 pontes, entradas idênticas às origens vigentes e links reescritos válidos.
- **Contagens após a reorganização:** 24 projetos ativos + 1 pasta-ponte, 311 arquivos nas pastas, 48 `SKILL.md` sob `PROJETOS/`, 27 entradas integrais + 13 pontes. Vitrines atualizadas no mesmo ciclo.
