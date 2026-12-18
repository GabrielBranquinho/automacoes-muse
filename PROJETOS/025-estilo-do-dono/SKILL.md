---
name: estilo-do-dono
description: Extrair o estilo de escrita do dono a partir de textos dele fornecidos por ele e transformar esse estilo numa skill reutilizável com placeholders de estilo (tom, estrutura, aberturas, o que nunca fazer), verificação de fatos e confidencialidade, aprovação do dono no início e autonomia crescente só após testes aprovados, com exceções permanentes de gasto e comercial/sensível como decisão do dono.
---

# Estilo do dono — skill genérica sanitizada

## O que é, em linguagem simples

É o método para o agente escrever **como o dono escreve**, sem inventar uma voz genérica e sem copiar a biografia de ninguém. O dono entrega textos que ele mesmo escreveu; o agente lê esse material, extrai os traços repetidos — tom, estrutura, aberturas, fechamentos, o que ele nunca faz — e transforma esses traços numa skill reutilizável, com placeholders de estilo que qualquer pessoa adapta aos próprios textos. A partir daí, cada texto novo nasce dos fatos conferidos e do estilo extraído, passa pela aprovação do dono no início e só ganha autonomia depois de testes aprovados por ele.

Três fronteiras definem o método e não são negociáveis. Primeira: **estilo se extrai de texto fornecido pelo dono**, nunca de suposição, de perfil público raspado sem autorização ou da biografia dele — traço sem evidência no material entregue não entra na skill. Segunda: **estilo não é fato** — a skill manda como dizer, nunca o que é verdade; número, data, nome e afirmação verificável são conferidos na fonte antes de entrar no texto, e o que não se confirma não se afirma. Terceira: **autonomia se conquista por teste aprovado** — no início o dono aprova cada texto exato; autonomia crescente só depois de uma série de testes aprovados com critério declarado antes; e gastar qualquer valor ou responder comercial, proposta ou assunto sensível é sempre decisão do dono, em qualquer nível de autonomia.

Quem baixa só este arquivo consegue aplicar o método inteiro: entrevista de adaptação, configuração com placeholders, extração do estilo com evidência contada, escrita com verificação de fatos e confidencialidade, portões de aprovação, exemplo preenchido fictício completo, limites com caso concreto e critério de pronto. Os arquivos vizinhos da pasta ([`README.md`](README.md), [`WORKFLOW.md`](WORKFLOW.md), [`PROMPT.md`](PROMPT.md), [`CONFIG.example.yaml`](CONFIG.example.yaml), [`TEMPLATES/registro.md`](TEMPLATES/registro.md), [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md), [`ANALISE/METODOLOGIA.md`](ANALISE/METODOLOGIA.md), [`LIMITACOES.md`](LIMITACOES.md), [`TESTES.md`](TESTES.md) e [`PRIVACIDADE.md`](PRIVACIDADE.md)) detalham cada peça; esta skill é autossuficiente sem eles.

## Quando usar / quando não usar

Use quando: o dono publica ou responde com frequência em nome próprio (posts, artigos, descrições de perfil ou de serviço, respostas rotineiras) e quer que o agente rascunhe ou publique no estilo dele sem aprovar cada vírgula para sempre; quando textos anteriores dele existem e ele pode fornecê-los; quando a correção repetida dele é sempre a mesma — "não é assim que eu escrevo" — e vale transformar a correção em regra registrada uma vez.

Não use quando: não há texto do dono para fornecer (sem material, não há estilo a extrair, só imitação inventada); o texto é jurídico, médico, financeiro ou de segurança e exige responsável técnico, não estilo; o objetivo é imitar outra pessoa, viva ou não, sem autorização dela — este método é para o dono escrever como ele mesmo, com material dele; ou o dono quer delegar decisão comercial, preço, proposta ou gasto junto com a escrita — isso nunca entra na skill, nem com autonomia máxima.

## As seis peças, uma a uma

### 1. Corpus fornecido pelo dono

O ponto de partida é um conjunto de textos escritos pelo dono e entregues por ele, com origem e data declaradas: quantos textos, de que tipos (post curto, texto longo, descrição de perfil, resposta a comentário), de que período e com quantas palavras no total. Corpus pequeno ou de um tipo só gera skill estreita e isso é declarado: três posts curtos provam abertura e tom de post curto, não provam como o dono escreve um texto longo. Texto que o dono não escreveu — legenda copiada, texto de terceiro colado, rascunho gerado por IA e aprovado sem edição — fica fora do corpus ou entra marcado como não autoral, porque extrair estilo de texto alheio contamina a skill inteira.

### 2. Extração com evidência contada

Cada traço de estilo entra na skill com a contagem que o sustenta no corpus: "abertura com cena concreta em 10 de 12 textos", "estrutura problema, decisão, resultado, limite em 9 de 12", "superlativo sem prova em 0 de 12". Traço que aparece uma vez é preferência possível, não regra; traço que nunca aparece vira candidato a "nunca fazer" só depois de o dono confirmar que a ausência é escolha, não acaso. A extração cobre, no mínimo: tom (direto, acolhedor, técnico, bem-humorado e em que dose), estrutura típica por tipo de texto, aberturas que ele usa e as que ele evita, como ele fecha (convite, pergunta específica, resumo, silêncio), tamanho típico e ritmo de frase, vocabulário próprio e termos que ele traduz em vez de usar crus, como ele apresenta número (com unidade, contexto e fonte ou sem), e a lista do que nunca fazer. Cada item é um placeholder de estilo na configuração: quem adapta troca o valor, nunca a estrutura da pergunta.

### 3. Skill de estilo reutilizável e sanitizada

O resultado da extração é uma skill curta e reutilizável: os placeholders de estilo preenchidos com os traços do dono, as regras de verificação e os portões. Sanitizada significa: nenhum dado pessoal, nenhuma biografia, nenhum nome de cliente, endereço, documento ou fato da vida do dono entra na skill — ela guarda **como ele escreve**, não **quem ele é**. Exemplo dentro da skill é fictício, de outra área, declarado; se um exemplo real for indispensável para ensinar o traço, ele entra generalizado até não identificar ninguém, ou fica no registro privado do dono, fora da skill. É isso que permite publicar o método, compartilhar a skill ou trocá-la de agente sem vazar a pessoa junto com o estilo.

### 4. Verificação de fatos antes do estilo

Texto novo começa pelos fatos, não pela frase bonita. Cada afirmação verificável — número, data, preço, prazo, nome, resultado, comparação — é conferida na fonte que o dono indicar ou em fonte primária, e o registro guarda afirmação, fonte e veredito: confirmado, corrigido ou removido por falta de fonte. Estilo nunca conserta fato: se o número não se confirma, ele sai do texto ou entra declarado como não verificado quando o dono autorizar essa forma; nunca entra arredondado, estimado em silêncio ou "melhorado" para caber na abertura. Depoimento, avaliação e resultado de cliente só entram com autorização e sem identificar quem não autorizou.

### 5. Confidencialidade como portão, não como revisão final

Antes de qualquer texto sair, ele passa pela conferência de confidencialidade: nome, endereço, documento, contato, foto, conversa privada e dado de cliente ou de terceiro não entram sem autorização específica da pessoa e do dono. Documento pessoal, quando o formato precisa ser mencionado, aparece só como máscara X — nunca com dígito real nem fictício plausível. O que o dono contou em conversa privada não vira conteúdo público por estar "no estilo dele": estilo autoriza a forma, nunca o assunto. Na dúvida entre publicar e segurar, segura e pergunta; texto segurado se publica depois, texto vazado não se desvaza.

### 6. Aprovação inicial e autonomia crescente por teste

No início, o dono aprova o texto exato antes de publicar ou enviar — pacote completo: texto final, onde vai, com que imagem ou link, e o que acontece depois (primeiro comentário, resposta esperada). Autonomia cresce por degraus declarados antes do teste, não por sensação: por exemplo, após 10 textos de teste aprovados, com as últimas 4 aprovações sem correção de estilo, o dono pode autorizar publicação rotineira sem aprovação prévia para um tipo de texto nomeado, mantendo registro de cada publicação e revisão periódica por amostragem. Correção do dono vira regra registrada na skill no mesmo ciclo, para ele não corrigir a mesma coisa duas vezes; correção repetida depois de registrada é defeito da skill, não do dono. E as exceções permanentes atravessam todos os degraus: gastar qualquer valor, responder proposta, preço, negociação, reclamação ou assunto sensível é sempre decisão do dono, com o agente preparando proposta exata e parando antes de enviar.

## Entrevista de adaptação

Antes de extrair qualquer estilo, pergunte ao dono e registre as respostas na configuração abaixo:

1. Quais textos seus você fornece para extrair o estilo — quantos, de que tipos, de que período — e confirma que foram escritos por você?
2. Para quais tipos de texto a skill vai escrever (post curto, texto longo, descrição de perfil ou serviço, resposta rotineira) e onde cada um é publicado ou enviado?
3. Quem é o leitor típico de cada tipo e o que ele já sabe — o texto pode pressupor contexto ou precisa partir do zero?
4. Quais traços você já sabe que quer manter e quais quer evitar, mesmo que apareçam no corpus — há hábito seu que a skill não deve aprender?
5. Onde ficam as fontes de fato (registros, planilhas, documentos, páginas oficiais) e quem confirma número ou afirmação quando a fonte não resolve?
6. O que nunca pode aparecer em texto público ou enviado em seu nome — pessoas, lugares, assuntos, dados — mesmo que seja verdade?
7. Qual é o critério de teste para ganhar autonomia: quantos textos aprovados, com quantas correções toleradas, para qual tipo de texto e com que revisão depois?
8. Quais são as exceções permanentes além de gastar e comercial/sensível, e para onde o agente encaminha o que cair nelas?

## Configuração de exemplo (placeholders)

Registre as respostas da entrevista aqui. Os campos são exatamente os do [`CONFIG.example.yaml`](CONFIG.example.yaml) desta pasta, com os mesmos nomes; nenhum executável lê este YAML — quem lê é o agente, como contrato de adaptação com o dono. A versão preenchida fica fora de repositório público: corpus real, fontes e registro de aprovações são operação do dono.

```yaml
dono:
  corpus_fornecido: "<quantos textos, tipos e período, entregues pelo dono>"
  autoria_confirmada: "<sim, todos escritos pelo dono / exceções marcadas>"
  tipos_de_texto: "<post curto, texto longo, descrição, resposta rotineira>"
  onde_publica: "<canal ou destino de cada tipo de texto>"
  leitor_tipico: "<quem lê e o que já sabe; pressupõe contexto ou parte do zero>"
estilo:
  tom: "<tom extraído do corpus, com contagem de evidência>"
  estrutura: "<estrutura típica por tipo de texto, com contagem>"
  aberturas: "<aberturas que usa e aberturas que evita>"
  fechamentos: "<como fecha: convite, pergunta específica, resumo>"
  tamanho_e_ritmo: "<tamanho típico e ritmo de frase por tipo>"
  vocabulario: "<termos próprios e termos que traduz em vez de usar crus>"
  numeros: "<como apresenta número: unidade, contexto, fonte>"
  nunca_fazer: "<lista do que nunca fazer, confirmada pelo dono>"
  nao_aprender: "<hábito do corpus que a skill não deve reproduzir>"
verificacao:
  fontes_de_fato: "<onde conferir número, data, nome e afirmação>"
  quem_confirma: "<quem decide quando a fonte não resolve>"
  sem_fonte: "<remover / declarar não verificado com autorização do dono>"
confidencialidade:
  nunca_publicar: "<pessoas, lugares, assuntos e dados proibidos>"
  autorizacao_terceiro: "<como depoimento, foto e dado de cliente são autorizados>"
autonomia:
  aprovacao_inicial: "<dono aprova texto exato antes de publicar ou enviar>"
  criterio_de_teste: "<quantos textos aprovados e correções toleradas por degrau>"
  degraus: "<o que cada degrau libera, por tipo de texto nomeado>"
  revisao_depois: "<amostragem e periodicidade da revisão do dono>"
  excecoes_permanentes: "<gastar e comercial/sensível sempre do dono, mais as dele>"
  para_onde_encaminha: "<onde o agente deixa proposta exata e para>"
registro:
  onde_fica: "<onde ficam corpus, extração, aprovações e correções>"
```

## Como funciona tecnicamente

O mecanismo é um ciclo com estado externo. Primeiro, o corpus é registrado com contagem e origem, e a extração produz a tabela de traços com evidência contada — numerador e denominador sempre, porque "ele sempre abre com cena" sem contagem é impressão, e impressão vira regra errada na primeira semana. Segundo, a skill de estilo é escrita a partir da tabela, com placeholders preenchidos, e o dono aprova a skill antes do primeiro texto: traço errado corrigido na skill custa uma linha; traço errado descoberto depois de dez textos custa dez correções. Terceiro, cada texto novo segue a ordem fixa fato, confidencialidade, estilo, portão: afirmações conferidas e registradas, varredura de confidencialidade, escrita no estilo extraído e aprovação conforme o degrau de autonomia vigente. Quarto, cada correção do dono é classificada — estilo, fato ou confidencialidade — e volta para a skill ou para a fonte no mesmo ciclo, com o registro mostrando correção antes e depois do degrau. Quinto, a medição compara correções por texto entre o início e o período recente, com denominador declarado, para o degrau seguinte ser decisão com número, não com cansaço de aprovar.

Duas separações técnicas sustentam o ciclo. Estilo e fato têm fontes diferentes e nunca se substituem: a skill de estilo não guarda número nenhum do dono, e a fonte de fato não manda no tom. E o registro é externo à conversa: corpus, tabela de traços, aprovações, correções e degrau vigente ficam em arquivo que o dono pode ler e outro agente pode retomar, porque autonomia sem registro é só confiança sem evidência.

## Portões de aprovação

- **Corpus:** nenhum estilo é extraído de texto que o dono não forneceu ou cuja autoria ele não confirmou. Material de terceiro, mesmo público, só entra com autorização dele e marcado como referência, nunca como voz do dono.
- **Skill:** o dono aprova a skill de estilo extraída antes do primeiro texto. Traço sem contagem de evidência ou "nunca fazer" sem confirmação dele não entra como regra.
- **Texto exato no início:** enquanto o degrau for o inicial, o dono aprova texto, destino e pacote completo antes de publicar ou enviar. Aprovação de tema não é aprovação de texto.
- **Fato sem fonte:** afirmação não confirmada não entra como fato. Remover é o padrão; declarar não verificado exige autorização do dono para aquele texto.
- **Confidencialidade:** dado de terceiro, conversa privada e assunto proibido param o texto, em qualquer degrau. Autorização genérica antiga não cobre caso novo sensível.
- **Degrau de autonomia:** só sobe com critério de teste cumprido e decisão registrada do dono, para tipo de texto nomeado. Degrau novo não se estende sozinho a outro tipo, canal ou assunto.
- **Exceções permanentes:** gastar qualquer valor e responder comercial, proposta, preço, negociação, reclamação ou sensível são sempre decisão do dono. O agente prepara a proposta exata, registra e para antes de enviar ou pagar.

## Exemplo preenchido (fictício)

Pessoa fictícia, de outra área, sem nenhum traço de dono real: Lia Prado, arquiteta paisagista autônoma fictícia, que publica posts sobre jardins residenciais e quer que o agente rascunhe no estilo dela.

Em 2026-02-02, Lia forneceu o corpus: 12 textos escritos por ela entre setembro de 2025 e janeiro de 2026 — 8 posts curtos, 2 textos longos e 2 descrições de serviço —, totalizando 4.860 palavras, média de 405 por texto, autoria confirmada por ela. A extração de 2026-02-03 contou os traços: abertura com cena concreta do jardim em 10 de 12 textos; estrutura problema, decisão, resultado, limite em 9 de 12; número sempre com unidade e contexto em 11 de 12; fechamento com pergunta específica ao leitor em 7 de 12; superlativo sem prova em 0 de 12; termo técnico sem tradução em 1 de 12, que ela confirmou ser deslize e mandou não aprender. A skill de estilo resultante registrou: tom direto e acolhedor, sem elogio vazio; abertura de cena, nunca abertura genérica do tipo "você sabia"; estrutura problema, decisão, resultado, limite; fechamento com pergunta específica; nunca prometer resultado garantido, nunca usar jargão sem traduzir, nunca inventar depoimento. Lia aprovou a skill em 2026-02-05, antes de qualquer texto novo.

O primeiro teste, em 2026-02-06, foi um post sobre canto de sombra: o rascunho abriu com cena ("o canto atrás da caixa d'água recebia sol só às sete da manhã"), apresentou o problema, a decisão de trocar a cobertura do solo, o resultado medido em 60 dias e o limite ("em sombra total o ano inteiro, esta solução não resolve"). Na verificação de fatos, 3 afirmações foram conferidas no registro de obra dela: 2 confirmadas e 1 corrigida — o prazo de cobertura era 60 dias, não 30 como o rascunho dizia. Lia aprovou com 2 correções de estilo: trocar uma frase de promessa ("nunca mais morre") por limite declarado e encurtar o fechamento. As 2 correções viraram regra registrada na skill no mesmo dia.

Entre 2026-02-06 e 2026-02-20, foram 10 textos de teste aprovados por ela, um a um, no degrau inicial. Correções de estilo: 9 nos primeiros 5 textos e 1 nos últimos 5, total 10; as últimas 4 aprovações foram sem correção de estilo. Afirmações verificadas no período: 23, com 2 corrigidas na fonte e 1 removida por falta de fonte. Cumprido o critério declarado antes do teste — 10 aprovados e últimas 4 aprovações sem correção de estilo —, Lia autorizou em 2026-02-21 o degrau seguinte, só para post curto rotineiro sobre jardim: publicação sem aprovação prévia, com registro de cada post e revisão dela por amostragem de 1 em cada 5. Texto longo, descrição de serviço e resposta a comentário continuaram no degrau inicial.

Em 2026-02-24, chegou uma mensagem de um condomínio fictício pedindo proposta e preço para o jardim da entrada, e no mesmo dia uma sugestão de impulsionar um post com anúncio pago. Os dois casos caíram nas exceções permanentes: o agente não respondeu preço nem impulsionou nada; preparou a proposta exata de resposta e a estimativa do anúncio no registro, avisou Lia e parou. A decisão comercial e a de gasto foram dela, como em qualquer degrau. Números fictícios, de caso inventado: o que se copia é o formato do corpus contado, da extração com evidência, do teste com critério e da exceção que para o agente, não os valores.

## Erros comuns

- **Extrair estilo de biografia.** Formação, emprego, cidade e trajetória do dono não são traço de escrita. Skill que guarda biografia vaza a pessoa junto com o estilo e ainda escreve pior, porque confunde assunto com voz.
- **Traço sem contagem.** "Ele é direto" sem numerador e denominador no corpus é impressão do agente. Impressão vira regra, regra errada gera correção repetida e o dono conclui que o método não funciona.
- **Aprender o deslize.** Corpus real tem pressa, erro e hábito que o dono não quer repetir. A entrevista pergunta o que não aprender, e a extração marca o deslize em vez de canonizá-lo.
- **Estilo consertando fato.** Número arredondado para caber na frase, prazo encurtado para a abertura ficar forte e depoimento inventado porque "soa como ele" são falsificação com boa ortografia. Fato se confere na fonte ou sai.
- **Autonomia por cansaço.** Dono cansado de aprovar não é critério de teste cumprido. Degrau sobe com série aprovada contada e decisão registrada, para tipo de texto nomeado — e desce de volta se a amostragem mostrar defeito.
- **Correção que não volta para a skill.** Corrigir o texto e não registrar a regra garante a mesma correção na semana seguinte. Correção classificada e registrada no mesmo ciclo é o que transforma aprovação em aprendizado.
- **Exceção tratada como rotina.** Proposta, preço, reclamação e gasto respondidos "no estilo dele" sem decisão dele são o erro mais caro do método: o estilo estava certo e a decisão não era do agente.

## Manutenção: a voz muda e a skill acompanha

Estilo extraído é fotografia do corpus fornecido, não retrato permanente do dono. Ele muda de canal, de público, de oferta e de jeito de escrever, e a skill que não acompanha passa a defender uma voz abandonada, gerando correção de tom repetida que parece teimosia do agente. A manutenção prevista é simples: corpus novo fornecido pelo dono dispara reextração registrada, com tabela de traços nova comparada à antiga sem apagar a anterior; tipo de texto novo entra com corpus daquele tipo e degrau inicial próprio; lista de nunca publicar e sinais de exceção são revisados quando a operação muda. Correção repetida depois de registrada é o sinal de manutenção vencida: em vez de corrigir o texto pela terceira vez, volta-se ao traço, ao corpus ou à fonte que está gerando a correção. Degrau de autonomia não precisa cair inteiro numa manutenção pequena, mas traço alterado volta a ser observado com atenção nomeada na amostragem seguinte, e assunto novo ou sensível volta ao degrau inicial mesmo com autonomia liberada para a rotina.

## O que esta skill não faz

Ela não escreve como outra pessoa, não extrai estilo de perfil público sem autorização, não transforma biografia em traço de escrita e não decide preço, proposta, desconto, reclamação ou gasto em nome do dono. Não garante que o leitor goste do texto, que o canal distribua ou que fato conferido na fonte indicada seja verdade absoluta. Não substitui responsável técnico em texto que exige assinatura qualificada, nem transforma aprovação antiga em autorização para caso novo sensível. Declarar o que a skill não faz, dentro dela, é parte do método: agente que conhece a fronteira encaminha o caso certo em vez de improvisar dentro do estilo.

## Limites honestos

O método reproduz traços observáveis de escrita a partir do corpus fornecido; não reproduz julgamento, repertório nem o que o dono diria sobre assunto que ele nunca tratou. Corpus pequeno, antigo ou de um tipo só gera skill estreita, e estilo do dono muda com o tempo — skill sem reextração periódica congela uma voz que ele já abandonou. Verificação de fatos depende da fonte indicada existir e estar certa; fonte errada com estilo perfeito produz texto convincente e errado. Autonomia crescente reduz aprovação prévia, não elimina risco: amostragem encontra defeito depois de publicado, e exceção permanente só protege se o agente reconhecer o caso como exceção. Detalhe de cada limite, com caso concreto, mecanismo e mitigação, em [`LIMITACOES.md`](LIMITACOES.md); roteiro para testar a sua adaptação em [`TESTES.md`](TESTES.md).

## Privacidade

O método é público; o corpus, a skill preenchida e o registro são do dono. Texto fornecido por ele, tabela de traços com os valores dele, fontes de fato, aprovações e correções ficam fora de repositório público e de arquivo compartilhado sem decisão dele. A skill sanitizada guarda placeholders de estilo e regras, sem dado pessoal nem biografia; exemplo é fictício, de outra área e declarado, e biografia disfarçada de exemplo reprova mesmo sem nome. Documento pessoal só aparece como máscara X, nunca com dígito real nem fictício plausível. Credencial de canal de publicação nunca entra em skill, configuração, registro ou prompt. Regras completas em [`PRIVACIDADE.md`](PRIVACIDADE.md).

## Critério de pronto e evidência

A extração está pronta quando: o corpus está registrado com quantidade, tipos, período, palavras e autoria confirmada; cada traço da skill tem contagem de evidência no corpus; o que não aprender está marcado; e o dono aprovou a skill antes do primeiro texto. Um texto está pronto quando: cada afirmação verificável foi conferida na fonte ou removida, a varredura de confidencialidade passou, o texto segue os traços registrados e o portão do degrau vigente foi cumprido — aprovação do texto exato no degrau inicial, registro e amostragem no degrau liberado. Um degrau de autonomia está pronto quando: o critério de teste declarado antes foi cumprido com contagem, o dono decidiu e registrou, o tipo de texto liberado está nomeado e as exceções permanentes continuam fora. A evidência é o registro acumulado em [`TEMPLATES/registro.md`](TEMPLATES/registro.md) — corpus, traços contados, aprovações, correções classificadas, fatos verificados e degraus —, não a sensação de que "está soando como ele". Conferência item a item em [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md).
