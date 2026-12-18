# Metodologia de análise — Engenharia reversa de vídeo + QA gate

## Para que serve, em linguagem simples

Este arquivo diz **como medir a referência e o vídeo produzido sem inventar número** — e como decidir, com o registro na mão, qual é a próxima mudança. O método tem duas metades: engenharia reversa da referência (transcrição, timeline, frames, regras aplicáveis) e portão de QA que barra entrega com defeito verificável em técnica, legenda, identidade, ritmo e afirmações.

A regra de ouro: **número só se for estrutura contável, regra declarada ou observação registrada**, sempre com o denominador ao lado — cortes sobre a duração, defeitos sobre os vídeos conferidos, visualizações sobre o tamanho da amostra. Estimativa é rotulada como estimativa, com a base; interpretação não ganha força de fato medido; o que não é observável de fora fica em "não verificado", sem preenchimento plausível.

## O que se mede: as quatro quantidades

### 1. Timeline medida da referência — cortes, cenas e legenda com conta

**Definição:** eventos com tempo extraídos do arquivo local pela rota declarada: número de cortes sobre a duração em segundos (ritmo médio de cortes por segundo), duração da cena mais longa, caracteres de legenda por segundo e tempos de gancho e entrega, registrados em timeline e JSON. Outra pessoa, com o mesmo arquivo e a mesma rota, confere e obtém o mesmo número — é isso que separa medido de impressão.

**Armadilha:** média de ritmo esconde a curva. Vídeo com começo frenético e fim parado pode ter a mesma média de um vídeo variado o tempo todo; por isso a timeline guarda a curva inteira, e a regra derivada declara onde a variação acontece. Transcrição sem rota verificável não entra como medido: marca-se "não transcrita" e segue-se com o observável.

### 2. Rótulos de evidência — quanto da análise é medido, estimado, interpretado, não verificado

**Definição:** afirmações da análise separadas nos quatro rótulos, somando o total de afirmações registradas: medido + estimativa + interpretação + não verificado = afirmações da análise. Estimativa sempre com a base declarada (contagem visual nos frames, por exemplo); retenção real, origem de tráfego e motivo da performance ficam em não verificado, porque de fora não são observáveis.

**Leitura do dado:** regra aplicável derivada de interpretação fraca carrega a fraqueza junto — o rótulo impede que ela circule como fato. Análise com quase tudo em interpretação e quase nada em medido é imitação vaga com vocabulário técnico; o denominador mostra isso sem discussão de gosto.

### 3. Defeitos do QA gate — por dimensão, sobre os vídeos conferidos

**Definição:** defeitos verificáveis encontrados no portão, quebrados pelas dimensões conferidas — técnica, legenda, identidade, ritmo e afirmações — somando o total de defeitos do período, com o número de vídeos que passaram pelo QA ao lado. Cada defeito reprova, volta para correção e é re-checado; vídeo aprovado depois de correção e vídeo segurado somam os vídeos conferidos.

**Armadilha:** contar só o vídeo final aprovado esconde quantas reprovações o portão fez — e portão que nunca reprova ou está perfeito ou não está conferindo. Defeito plantado em teste também conta como evidência de que o portão barra, registrado como teste, não como defeito de produção.

### 4. Iteração e amostra — uma mudança nomeada por vez, sem condenar formato com pouco dado

**Definição:** cada vídeo novo registra a **uma** mudança nomeada vinda da avaliação do anterior, e o desempenho é lido com o tamanho da amostra ao lado: visualizações e respostas sobre quantos vídeos, em qual plataforma, em quanto tempo. Amostra pequena é declarada insuficiente para concluir que roteiro, conta ou distribuição são o gargalo.

**Falha conta:** transcrição inventada, métrica de retenção inventada, identidade conferida só no início, nota inflada escondendo o teto da rota e publicação sem aprovação do pacote exato entram no relatório como falha do método, mesmo num período "bom no geral". Falha escondida vira defeito repetido — e QA que reduz defeito verificável não deve ser lido como promessa de alcance.

## Como decidir o ajuste com esses números

- **Defeito concentrado numa dimensão:** atacar aquela dimensão na produção (legenda atrasando sempre pede ajuste de sincronia, não roteiro novo); o número mostra onde o processo nasce fraco.
- **Análise rica em interpretação, pobre em medido:** voltar à extração — timeline, frames e transcrição com rota — antes de derivar regra nova.
- **Desempenho fraco com amostra pequena:** não culpar roteiro, formato ou conta sem base; distribuição pode ser o gargalo. Declarar insuficiente, manter uma mudança nomeada por iteração e esperar a amostra fechar.
- **QA aprovando tudo sem reprovar nunca:** testar o portão com defeito plantado (legenda atrasada, afirmação sem prova) e confirmar a reprovação com o defeito exato; portão não testado é portão presumido.

Limiares de decisão (atraso máximo de legenda, caracteres por segundo, tamanho de amostra para julgar formato) são escolha de quem opera, registrada antes de olhar o resultado. Limiar inventado depois de ver o número é justificativa, não critério.

## Exemplo preenchido (fictício)

Referências, vídeos e números inventados para mostrar as contas fechando; não são dados de ninguém nem medição real.

**Análise fictícia:** referência de culinária rápida, arquivo local de 30 segundos e 1080x1920. Timeline medida: 36 cortes em 30 segundos, média de 1,2 corte por segundo (36 dividido por 30); cena mais longa de 2,0 segundos; legenda média de 13 caracteres por segundo; resultado visível no primeiro frame e primeira fala aos 0,5 segundo.

**Rótulos:** 12 afirmações registradas na análise: 6 medidas, 2 estimativas com base declarada, 3 interpretações e 1 não verificada — retenção real (6+2+3+1 = 12). A regra aplicável derivada declara de qual rótulo nasceu.

**QA do período fictício:** 6 vídeos produzidos passaram pelo portão; 9 defeitos verificáveis encontrados: legenda 4, identidade 2, ritmo 2 e afirmações 1 (4+2+2+1 = 9), nenhum técnico. Depois de correção e re-checagem, 5 foram aprovados para aprovação do dono e 1 ficou segurado por afirmação sem prova que não saiu do roteiro (5+1 = 6 vídeos conferidos). Um defeito plantado de legenda atrasada 0,8 segundo reprovou no teste do portão, registrado como teste.

**Iteração e amostra:** cada vídeo registrou uma mudança nomeada vinda do anterior; desempenho lido sobre 6 vídeos é declarado amostra pequena, insuficiente para condenar formato ou roteiro. Decisão registrada do exemplo: corrigir a sincronia de legenda na produção (dimensão com 4 dos 9 defeitos), manter uma mudança por iteração e remedir quando a amostra fechar o tamanho combinado.

## Registro histórico (rotulado)

A operação original deste projeto tem registro histórico próprio, com análises e registros de QA datados do ambiente do autor. Números pessoais dessa operação não são copiados para cá como resultado esperado: quem instala mede a própria referência, os próprios defeitos por dimensão e a própria amostra, como manda o método acima. Estrutura do método (saídas em JSON, timeline e frames; dimensões do QA; uma mudança nomeada por iteração; amostra pequena não culpa roteiro sem base) é regra declarada, apresentada como regra, não como medição.

## Limites desta metodologia

- **Análise não prova por que um vídeo performou.** Tema, horário e conta também explicam desempenho; a metodologia mede estrutura e defeito, e registra a explicação como interpretação, não como causa provada.
- **QA reduz defeito verificável; não garante distribuição.** Vídeo tecnicamente perfeito pode alcançar pouca gente, e o registro de QA não é promessa de alcance.
- **O que não foi registrado não entra.** QA sem registro de defeito e re-checagem é dado sobre a disciplina de registro, não buraco para preencher com chute. A qualidade da análise é a qualidade do registro que a alimenta.
