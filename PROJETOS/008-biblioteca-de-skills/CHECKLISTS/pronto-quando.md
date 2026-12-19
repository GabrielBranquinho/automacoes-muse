# Pronto quando — Biblioteca e inventário de skills, ferramentas e plugins

## Para que serve, em linguagem simples

Esta é a **conferência final da instalação** da biblioteca de skills: o conjunto de arquivos individuais baixáveis, cada um autossuficiente — quem baixa um único `.md`, coloca na própria IA e ela faz as perguntas de adaptação antes de executar, sem precisar do resto do repositório nem dos dados do autor. Cada item só pode ser marcado com evidência observada: skill lida letra por letra, exemplo preenchido sem placeholder, varredura sem dado pessoal, catálogo batendo com as pastas. Item marcado por impressão publica skill rasa com cara de pronta, que quebra na mão de quem baixou.

Use assim: copie a lista para o registro da sua biblioteca, marque por skill e para o conjunto, anotando onde a evidência está. Item que não puder ser marcado vira tarefa com motivo exato. O fluxo está em [`../WORKFLOW.md`](../WORKFLOW.md) e os testes em [`../TESTES.md`](../TESTES.md).

## A lista

### Cada skill, uma a uma

- [ ] **Entrevista de adaptação respondida para a biblioteca e padrão definido.**
  Evidência: registro de quais skills entram, para quem são escritas e qual é o padrão de arquivo: linguagem fácil (o que é, para que serve, como usar, exemplo preenchido) mais linguagem técnica (mecanismo, limites com caso concreto, evidência). Reprova se: "genérico" for usado como desculpa para arquivo raso — genérico aqui significa adaptável por placeholders para qualquer pessoa, nunca curto ou sem explicação.
- [ ] **Skill autossuficiente: entrevista, configuração, passo a passo, portões, exemplo, limites, pronto, erros e privacidade.**
  Evidência: leitura integral do arquivo mostrando todas as seções, com a entrevista coberta por bloco de configuração com placeholders que recebe cada resposta. Reprova se: a entrevista mandar "registre na configuração abaixo" e abaixo não existir configuração — instrução para seção inexistente é defeito clássico de arquivo copiado entre projetos.
- [ ] **Exemplo preenchido completo, fictício e sem placeholder.**
  Evidência: exemplo com nomes, valores e textos fictícios declarados, exercitando o núcleo do método, sem nenhum `<...>` restante e sem traço da biografia de quem escreveu. Reprova se: exemplo "fictício" reproduzir formação, anos, função ou restrições reais do autor com o nome trocado — biografia também é dado pessoal.
- [ ] **Portões de aprovação dentro do texto da skill.**
  Evidência: skill que manda gastar, publicar ou falar com terceiros exige aprovação sobre conteúdo e destino exatos, escrita no próprio arquivo. Reprova se: o portão morar só na cabeça de quem escreveu e quem baixou executar sem ele.
- [ ] **Limites honestos com caso concreto e o que a skill não promete.**
  Evidência: limites nomeados com situação concreta de falha e mitigação, fiéis ao método. Reprova se: limite for frase genérica ("pode haver erros") que não ensina onde quebra.

### Conjunto e catálogo

- [ ] **Catálogo único batendo com as pastas, contagem fechando.**
  Evidência: cada skill do catálogo existe como arquivo, cada arquivo está no catálogo, e o total declarado soma as linhas. Reprova se: catálogo anunciar skill que não existe ou esconder skill publicada.
- [ ] **Status honesto por skill: em uso, experimental ou aposentada.**
  Evidência: status registrado e coerente com a realidade de uso. Reprova se: skill experimental for vendida como testada, ou aposentada continuar recomendada sem aviso.
- [ ] **Sanitização conferida: sem caminho local, nome pessoal, credencial ou dado privado.**
  Evidência: varredura ampliada de cada arquivo publicado — nome, local, código, formação, instituições, funções, restrições e plataformas pessoais — sem nenhum termo. Reprova se: varredura procurar só nome e deixar biografia passar.
- [ ] **Leitura de volta do publicado contra o staging.**
  Evidência: arquivo relido na fonte publicada, idêntico ao aprovado, link do catálogo abrindo o arquivo certo. Reprova se: "publicado" for afirmado sem reler — publicação pode ter ido para o lugar errado ou com versão velha.
- [ ] **Mudança registrada com data a cada alteração de skill.**
  Evidência: registro do que mudou e quando, para quem baixou saber se a cópia dele envelheceu. Reprova se: skill mudar em silêncio e cópias antigas continuarem circulando como se fossem atuais.

### Terceiros e privacidade

- [ ] **Skill de terceiros inspecionada antes de qualquer uso.**
  Evidência: leitura integral do texto de terceiros, script rodado isolado se houver, nenhuma credencial ou permissão ampla concedida por indicação. Reprova se: trava de segurança bloquear e a skill for instalada mesmo assim "porque foi recomendada" — equivalente próprio se escreve, trava não se contorna.
- [ ] **Nenhuma skill publicada contém instrução para contornar segurança.**
  Evidência: leitura conferindo que nenhum arquivo manda gastar, publicar ou falar com terceiros sem portão, nem ensina a furar limite de plataforma. Reprova se: atalho perigoso estiver escondido no meio de passo a passo legítimo.
- [ ] **Avisos configurados e testados.**
  Evidência: aviso recebido para skill nova, alterada ou aposentada, distinguindo mudança de resumo de rotina. Reprova se: biblioteca mudar sem ninguém saber o que entrou ou saiu.

## Exemplo preenchido (fictício)

Biblioteca e números inventados para mostrar a lista fechada; não são dados de ninguém.

- [x] Padrão definido: fácil mais técnico, exemplo preenchido fictício, limites com caso concreto, placeholders adaptáveis.
- [x] Biblioteca fictícia com 9 skills, cada uma lida integralmente: entrevista coberta por configuração, passo a passo, portões, exemplo sem placeholder, limites, pronto, erros e privacidade nas 9.
- [x] Exemplos fictícios de outras áreas (confeitaria, jardinagem, papelaria), sem biografia de quem escreveu.
- [x] Portões de gasto e publicação dentro do texto das skills que executam ação externa.
- [x] Catálogo com 9 linhas batendo com 9 pastas; status: 7 em uso e 2 experimentais (7+2=9), declarados.
- [x] Varredura ampliada sem termo pessoal nas 9; leitura de volta idêntica ao aprovado, links abrindo os arquivos certos.
- [x] Registro de mudanças com data iniciado; 1 skill de terceiros inspecionada e recusada por pedir credencial ampla, equivalente próprio anotado na fila.
- [x] Aviso de skill nova testado.

## O que esta lista não prova

Lista fechada prova que a biblioteca estava completa, sanitizada e coerente na data da conferência; não prova que baixar a skill instala conector ou concede permissão no ambiente de quem baixou, como declara [`../LIMITACOES.md`](../LIMITACOES.md). Cada ambiente adapta pré-requisitos. Skill nova ou alterada reabre os itens dela e os do catálogo: confira de novo antes de confiar de novo — e quem executa não declara a própria skill perfeita; verificador independente lê antes do fechamento.

## Inventário (absorvido do antigo projeto 006 em 18/12/2026)

Este arquivo também cobre o inventário de skills, ferramentas e plugins: fontes configuradas (próprias, sistema, conectores, ferramentas), origem e permissão de edição por item (próprio editável, sistema somente leitura, cópia editável quando criada), refresh periódico com diferença (entrou/saiu/mudou, total batendo com a soma das origens), item removido marcado ou fora do catálogo — nunca fantasma — e a regra de que listar não autoriza instalar, conceder credencial ou ampliar permissão. Descrição é declaração do item, não prova de funcionamento.
