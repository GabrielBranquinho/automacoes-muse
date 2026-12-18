# Pronto quando — Ferramentas complementares

## Para que serve, em linguagem simples

Esta é a **conferência final da instalação** do projeto agregador: as skills complementares — infográfico animado, conto narrado, design visual, motion design, Remotion/GSAP, teste de página e automação local com n8n — moram num projeto só, cada uma em arquivo próprio baixável, e uma skill roteadora escolhe a ferramenta certa pelo tipo de saída pedida, mantém as regras comuns num lugar só e entrega com o artefato final conferido. Sem agregador, skill avulsa espalhada não é encontrada na hora do uso e regra de qualidade é duplicada em cada arquivo, envelhecendo em cópias diferentes.

Cada item só pode ser marcado com evidência observada: pedido roteado com o porquê registrado, ferramenta anunciada antes de começar, artefato final aberto e conferido, nada publicado sem aprovação do item exato. Item marcado por impressão ("acho que escolheu certo") não fecha a instalação; a escolha errada some dentro da entrega quando o porquê não é registrado.

Use assim: copie a lista para o registro da sua instalação, marque item a item conforme a evidência aparece e anote ao lado onde ela está (registro de uso, artefato conferido, aprovação registrada). Item que não puder ser marcado não é pulado: o motivo exato fica registrado e vira a próxima tarefa. O fluxo completo está em [`../WORKFLOW.md`](../WORKFLOW.md) e os testes detalhados em [`../TESTES.md`](../TESTES.md).

## A lista

### Agregador e roteadora (antes do primeiro pedido)

- [ ] **Ferramentas mantidas listadas, cada skill individual em arquivo próprio baixável.**
  Evidência: lista das ferramentas complementares e pasta onde as skills individuais vivem, cada uma com frontmatter válido e autossuficiente para baixar sozinha. Reprova se: skill individual depender de arquivo que quem baixa não tem — agregador não é desculpa para arquivo com buraco.
- [ ] **Ferramentas instaladas e ausentes no seu ambiente declaradas.**
  Evidência: configuração separando o que existe no ambiente do que não existe. Reprova se: ferramenta ausente for tratada como instalada — quem reproduz em outro ambiente precisa saber o que instalar ou substituir, e ferramenta que não existe é declarada ausente, não fingida como disponível.
- [ ] **Regras comuns centralizadas num lugar só, não copiadas em cada skill.**
  Evidência: regras que valem para todas — anunciar a ferramenta, conferir o artefato final, não publicar sem aprovação do item exato — escritas uma vez na roteadora. Reprova se: regra comum estiver duplicada nas skills individuais, porque corrigir a regra exigiria repetir a correção e alguma cópia ficaria velha.
- [ ] **Critério de promoção escrito: operação e métrica próprias viram projeto próprio.**
  Evidência: critério registrado na configuração para a skill sair do agregador. Reprova se: skill com operação e métrica próprias continuar inflando o agregador até virar gargalo — o critério manda promover, não acumular.

### Roteamento e execução

- [ ] **Pedido classificado pelo tipo de saída antes de escolher a ferramenta.**
  Evidência: registro de uso com o pedido em uma frase e o tipo de saída esperada — imagem estática, vídeo animado, conto narrado, página testada, fluxo automatizado. Reprova se: a ferramenta for escolhida pelo nome que o pedido citou sem conferir a saída, porque é a saída que decide.
- [ ] **Saída ambígua esclarecida antes do roteamento, não roteada no chute.**
  Evidência: pedido ambíguo ("faz um negócio bonito aí") com esclarecimento registrado antes da escolha. Reprova se: ambiguidade cair na ferramenta errada e o erro só aparecer no artefato pronto.
- [ ] **Uma ferramenta por saída, anunciada antes de começar, com o porquê registrado.**
  Evidência: registro com ferramenta escolhida, por que ela e não outra, e anúncio feito antes da execução; troca de ferramenta no meio é nova escolha, anunciada de novo com o porquê. Reprova se: o dono descobrir o que rodou no ambiente dele só na entrega, ou o campo "por quê" ficar vazio — é ele que torna a escolha contestável depois.
- [ ] **Só a skill individual da ferramenta escolhida carregada.**
  Evidência: registro nomeando o arquivo da skill carregada, um só por saída. Reprova se: todas as skills forem carregadas de uma vez, gastando contexto e misturando regras de ferramentas que não vão rodar.
- [ ] **Combinação de segunda ferramenta só com lacuna nomeada.**
  Evidência: quando houver combinação, a lacuna que a primeira ferramenta não cobre e a segunda cobre, escrita no registro; sem lacuna, combinação registrada como "nenhuma". Reprova se: ferramentas forem combinadas por complexidade gratuita.

### Conferência, publicação e registro

- [ ] **Artefato final conferido, nunca só o código que o gerou.**
  Evidência: conferência registrada sobre o resultado — frames do vídeo, página renderizada, fluxo executado, peça visual aberta em tamanho real e em miniatura quando couber. Reprova se: entrega for declarada pronta conferindo só o código, com render quebrado ou página errada — código certo com artefato errado é entrega errada.
- [ ] **Nada publicado sem aprovação específica do item exato.**
  Evidência: estado de publicação registrado por item — não publicado, ou publicado com aprovação específica daquele item; "não publicado" é estado normal e frequente. Reprova se: algo for publicado porque "ficou pronto", sem aprovação do item exato, ou credencial for usada sem aprovação.
- [ ] **Estado entregue declarado: pronto, ou parcial com o que falta dito.**
  Evidência: registro de uso completo — pedido, ferramenta e porquê, skill carregada, combinação, anúncio, conferência, publicação e estado. Reprova se: entrega parcial for declarada pronta, ou o registro ficar incompleto a ponto de a próxima escolha parecida não poder aprender com esta.

## Exemplo preenchido (fictício)

Pedido, conto e números inventados para mostrar a lista fechada com evidência; não são dados de ninguém.

- [x] Ferramentas mantidas listadas — infográfico animado, conto narrado, design visual, motion, Remotion/GSAP, teste de página e automação local com n8n — cada skill em arquivo próprio na pasta do projeto, com frontmatter válido.
- [x] Ambiente declarado: ferramentas de design e animação instaladas; n8n ausente neste ambiente fictício, registrada como ausente.
- [x] Regras comuns escritas uma vez na roteadora: anunciar a ferramenta, conferir o artefato final, não publicar sem aprovação do item exato.
- [x] Critério de promoção registrado: operação e métrica próprias fazem a skill virar projeto próprio.
- [x] Pedido registrado: capa vertical para conto já aprovado, título legível em miniatura; saída: imagem estática.
- [x] Nenhuma ambiguidade neste pedido; num pedido anterior fictício, "faz um negócio bonito" foi esclarecido antes de rotear.
- [x] Ferramenta escolhida: design visual, porque a saída é peça estática — infográfico animado faria vídeo e motion animaria uma capa que deve ficar parada; anunciada antes de começar.
- [x] Só a skill de design visual foi carregada, arquivo nomeado no registro.
- [x] Combinação: nenhuma, registrada como nenhuma.
- [x] Artefato final aberto e conferido em tamanho real e em miniatura: título legível nos dois, nenhuma marca de terceiro na arte, margem de segurança respeitada.
- [x] Publicação: não publicado, aguardando aprovação do item exato; nenhuma credencial usada.
- [x] Estado entregue declarado: pronto para aprovação, com o registro de uso completo.

## O que esta lista não prova

Lista fechada prova que o agregador e a roteadora operaram nos casos conferidos; não prova que cada skill individual é profunda — registro de uso bem preenchido não compensa skill rasa, como declara [`../LIMITACOES.md`](../LIMITACOES.md). Se a ferramenta de vídeo não declara resolução, ritmo e QA próprios, o defeito é da skill dela, e este registro só o torna visível; elevar a skill individual é outro trabalho. A roteadora também não aprofunda ferramenta nenhuma: ela escolhe, aplica as regras comuns e torna a escolha auditável.
