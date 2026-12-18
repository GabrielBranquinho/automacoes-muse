# Limitações — Inventário de skills, ferramentas e plugins

## Para que serve este arquivo, em linguagem simples

Este arquivo diz o que o catálogo pesquisável de skills, ferramentas e plugins **não** garante, mesmo atualizado todo dia. Ele serve para você não confundir "está no inventário" com "funciona, está disponível e pode ser usado sem risco" — três coisas diferentes que um catálogo bonito tende a fundir numa só.

## O que este projeto não promete

O inventário lista o que existe nas fontes consultadas — skills próprias, skills do sistema, conectores e ferramentas instaladas — com nome, descrição, origem, permissão de edição e data de atualização. Ele não garante que uma ferramenta externa continua disponível, que uma skill faz o que a descrição promete, nem que usar qualquer item do catálogo é seguro para o seu caso.

## Limite 1 — Catálogo desatualizado vira fonte de verdade falsa

**Caso concreto (fictício):** uma skill de resumo foi removida do sistema na segunda, mas o inventário, sem refresh há duas semanas, continua listando-a como disponível. Você monta um plano contando com ela, descobre a ausência no meio da execução e perde a tarde refazendo a rota.

**Por que acontece:** catálogo é fotografia das fontes num momento. Sem refresh com registro de mudança, a fotografia envelhece em silêncio e continua parecendo atual — o pior tipo de desatualização é a que não se anuncia.

**Mitigação e rede de segurança:** refresh periódico agendado, com registro do que entrou, saiu ou mudou desde o último ciclo, e data de atualização visível por item e do catálogo inteiro. Item que some da fonte sai do catálogo ou é marcado removido, nunca fica fantasma. Catálogo velho deve parecer velho: se o refresh falhar, a falha aparece, em vez de a página antiga continuar fingindo frescor.

## Limite 2 — Descrição promete, inventário repete, ninguém testou

**Caso concreto (fictício):** uma ferramenta se descreve como "exporta relatórios em qualquer formato". O inventário traduz e resume a descrição fielmente. Na hora de usar, "qualquer formato" era só dois formatos, e o que você precisava não estava entre eles. O inventário não mentiu — repetiu uma promessa não verificada com cara de fato catalogado.

**Por que acontece:** normalizar e traduzir descrição não é testar capacidade. O catálogo trabalha com o que cada item declara sobre si, e declaração de fabricante ou autor é material de venda, não medição.

**Mitigação e rede de segurança:** a descrição do catálogo copia o que o item declara, sem inventar capacidade que ele não declara — e sem enfeitar a que ele declara. Quando uma capacidade for decisiva para um plano, ela é verificada no item real antes de o plano depender dela. Inventário orienta a escolha; quem prova é o uso conferido.

## Limite 3 — Estar catalogado não é estar autorizado nem ser seguro

**Caso concreto (fictício):** uma skill de terceiros aparece no inventário porque está instalada no ambiente. Alguém conclui que, se está no catálogo, pode ser executada com acesso amplo aos arquivos. A skill, nunca inspecionada, pede credencial e permissão que ninguém avaliou.

**Por que acontece:** inventário responde "o que existe", não "o que pode rodar". Misturar as perguntas transforma lista de presença em autorização implícita.

**Mitigação e rede de segurança:** catálogo não é autorização de instalação nem de execução. Skill de terceiros não é instalada sem inspeção, e script de terceiros roda isolado antes de qualquer confiança. Permissão de edição é marcada por item — próprio editável, sistema somente leitura, cópia editável quando criada — para ninguém editar o que não deve achando que pode.

## Limite 4 — Editar a cópia não edita o original, e vice-versa

**Caso concreto (fictício):** você cria uma cópia editável de uma skill do sistema e melhora a cópia por semanas. O sistema atualiza a original, sua cópia fica para trás sem as correções — e o inventário, se não distinguir as duas, mostra uma linha só, escondendo que existem duas versões divergindo.

**Por que acontece:** cópia editável é um item novo com vida própria. Sem origem e data claras, cópia e original se confundem, e a pergunta "qual versão está valendo" fica sem resposta.

**Mitigação e rede de segurança:** cada item carrega origem, caminho ou identificador e data de atualização, e cópia é registrada como cópia, ligada ao original. Editar skill própria grava no arquivo real e é relido para confirmar — edição que não relê é edição que pode não ter acontecido.

## Limite 5 — Fonte fora do alcance some do catálogo sem deixar rastro

**Caso concreto (fictício):** uma das fontes do inventário — digamos, a lista de conectores — falha na coleta do dia por login expirado. O catálogo novo sai sem nenhum conector, e quem compara os totais conclui que os conectores foram removidos do sistema. Nada foi removido; a coleta é que não enxergou.

**Por que acontece:** ausência no catálogo tem duas causas opostas: o item saiu da fonte ou a fonte não foi lida. Sem distinguir, o refresh transforma falha de leitura em fato falso.

**Mitigação e rede de segurança:** falha de coleta é registrada como falha, com a fonte nomeada, e o catálogo declara cobertura parcial naquele ciclo. Item só é marcado removido quando a fonte foi lida com sucesso e ele não estava lá. Login expirado, limite de taxa e bloqueio param aquela fonte e são reportados pelo nome, sem tentativa repetida em loop.

## Limite 6 — Tradução e resumo podem achatar o detalhe que importa

**Caso concreto (fictício):** o detalhe original de uma ferramenta, em outro idioma, diz que ela funciona "somente com arquivos locais". O resumo traduzido vira "trabalha com arquivos". A restrição que decidiria seu uso sumiu no resumo, e o catálogo passou a prometer mais que o item.

**Por que acontece:** resumir é escolher o que fica, e quem resume sem conhecer seu uso pode cortar justamente a condição que importava. Detalhe completo e resumo são coisas diferentes com funções diferentes.

**Mitigação e rede de segurança:** a página pesquisável traz filtro por origem e detalhe completo por item, não só o resumo; tradução e resumo servem para encontrar, o detalhe serve para decidir. Restrição, pré-requisito e limite declarados pelo item são preservados no detalhe, nunca resumidos para fora da existência.

## Como usar estes limites na prática

1. **Ao consultar:** olhe a data de atualização do catálogo e do item antes de confiar. Catálogo velho é hipótese, não inventário.
2. **Ao escolher uma ferramenta:** descrição catalogada orienta; capacidade decisiva se verifica no item real antes de o plano depender dela.
3. **Ao ver item sumir:** pergunte se a fonte foi lida ou falhou. Remoção e falha de coleta têm o mesmo sintoma e tratamentos opostos.

## Resumo em uma frase

O inventário garante lista pesquisável, datada e com origem e permissão de tudo que as fontes consultadas declaram; ele não garante disponibilidade futura, capacidade testada nem segurança de uso.
