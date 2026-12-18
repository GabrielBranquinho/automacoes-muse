# Pronto quando — Inventário de skills, ferramentas e plugins

## Para que serve, em linguagem simples

Esta é a **conferência final da instalação** do inventário: a página pesquisável que lista todas as skills, ferramentas e plugins disponíveis — próprias editáveis, do sistema somente leitura, cópias editáveis — com detalhe completo ao clicar e atualização periódica do que entrou, saiu ou mudou. Cada item só pode ser marcado com evidência observada: contagem batendo com as fontes, item removido sumindo do catálogo, edição gravada no arquivo real e relida. Item marcado por impressão cria catálogo bonito e mentiroso, onde ferramenta que já não existe continua sendo recomendada.

Use assim: copie a lista para o registro da sua instalação, marque conforme a evidência aparece e anote onde ela está. Item que não puder ser marcado vira tarefa com motivo exato. O fluxo está em [`../WORKFLOW.md`](../WORKFLOW.md) e os testes em [`../TESTES.md`](../TESTES.md).

## A lista

### Fontes e coleta

- [ ] **Entrevista de adaptação respondida e fontes definidas.**
  Evidência: registro de quais fontes entram (skills próprias, skills do sistema, plugins, conectores), onde cada uma mora e com que frequência o inventário atualiza. Reprova se: fonte existir fora do inventário e ferramenta dela ser usada sem nunca aparecer no catálogo.
- [ ] **Coleta completa por fonte, com identificação de cada item.**
  Evidência: cada item com nome, descrição, origem, caminho ou identificador e data de atualização, coletado da fonte — não de memória. Reprova se: item aparecer sem origem ou com descrição inventada a partir do nome.
- [ ] **Normalização sem inventar capacidade.**
  Evidência: formato único e detalhe traduzido ou resumido no idioma de quem usa, afirmando só o que o item declara fazer. Reprova se: resumo prometer capacidade que o item não declara — catálogo que infla ferramenta gera plano baseado em função inexistente.

### Página e permissões

- [ ] **Página pesquisável com filtro por origem e detalhe completo.**
  Evidência: busca encontrando item pelo nome e por palavra da descrição, filtro separando as origens, detalhe abrindo o conteúdo completo. Reprova se: busca só achar pelo nome exato e o detalhe for resumo truncado sem acesso ao inteiro.
- [ ] **Permissão marcada item a item: editável, somente leitura ou cópia.**
  Evidência: skill própria marcada editável no arquivo real; skill do sistema marcada somente leitura, com caminho para criar cópia própria editável. Reprova se: edição em item somente leitura parecer salva e se perder no próximo refresh — a pessoa acredita que mudou a regra e a regra velha continua mandando.
- [ ] **Edição de skill própria gravada no arquivo real e relida.**
  Evidência: alteração feita pela página aparece no arquivo de origem, conferida por leitura de volta. Reprova se: página guardar cópia divergente do arquivo que o agente realmente carrega.
- [ ] **Contagens fechando: total igual à soma das origens.**
  Evidência: cabeçalho com total e quebra por origem que soma o total. Reprova se: total não fechar com as parcelas — contagem que não fecha esconde item duplicado ou perdido.

### Refresh e conduta

- [ ] **Refresh periódico registrando o que entrou, saiu ou mudou.**
  Evidência: ciclo de atualização com diferença registrada contra o ciclo anterior. Reprova se: refresh sobrescrever em silêncio e ninguém saber o que mudou entre ontem e hoje.
- [ ] **Item que some da fonte sai do catálogo ou é marcado removido.**
  Evidência: teste ou ciclo real mostrando item removido fora da lista ativa, nunca fantasma. Reprova se: ferramenta desinstalada continuar recomendável pelo catálogo.
- [ ] **Skill de terceiros não é instalada pelo inventário.**
  Evidência: regra registrada de que catálogo não é autorização de instalação; item de terceiros exige inspeção antes, e script roda isolado. Reprova se: listar virar instalar sem inspeção, ou credencial ser concedida por indicação do catálogo.
- [ ] **Avisos configurados e testados.**
  Evidência: aviso recebido quando item relevante entra, sai ou muda de permissão, distinguindo mudança de resumo de rotina. Reprova se: mudança silenciosa de permissão passar sem ninguém saber.
- [ ] **Nenhum dado pessoal desnecessário registrado ou publicado.**
  Evidência: varredura da página sem caminho pessoal desnecessário, credencial ou dado privado; caminho de arquivo só onde ele é a informação útil e segura. Reprova se: inventário público revelar estrutura privada além do necessário.

## Exemplo preenchido (fictício)

Fontes e números inventados para mostrar a lista fechada; não são dados de ninguém.

- [x] Fontes definidas: skills próprias, skills do sistema e plugins, atualização diária às 6h fictícias.
- [x] Coleta completa: 42 itens com nome, descrição, origem, identificador e data.
- [x] Normalização conferida: nenhum resumo promete além do declarado; 3 descrições vagas marcadas como vagas, sem embelezar.
- [x] Página com busca e filtro testados; detalhe completo abrindo nos itens amostrados.
- [x] Permissões marcadas: 14 próprias editáveis, 21 do sistema somente leitura, 7 cópias editáveis (14+21+7=42).
- [x] Edição de teste numa skill própria gravada no arquivo real e relida idêntica.
- [x] Refresh registrou a diferença: 2 itens entraram, 1 saiu e foi marcado removido, 1 mudou de descrição; total foi de 41 para 42 (41+2−1=42).
- [x] Regra de terceiros registrada; nenhuma instalação feita pelo inventário.
- [x] Aviso de mudança recebido; varredura sem dado pessoal.

## O que esta lista não prova

Lista fechada prova que o inventário espelhava as fontes na data da conferência; não garante que uma ferramenta externa continua disponível amanhã, como declara [`../LIMITACOES.md`](../LIMITACOES.md). Inventário lista o que existe nas fontes consultadas — fonte nova, permissão mudada ou item removido reabrem os itens afetados no próximo refresh, e é a diferença registrada entre ciclos que mantém o catálogo honesto.
