# Limitações — Biblioteca e inventário de skills, ferramentas e plugins

## Para que serve este arquivo, em linguagem simples

Este arquivo diz o que a biblioteca de skills próprias — cada skill como arquivo Markdown autossuficiente que outra pessoa pode baixar, adaptar e usar na própria IA — **não** garante, mesmo com catálogo e regras de segurança. Ele serve para quem publica não prometer o que o arquivo não entrega, e para quem baixa saber o que ainda precisa fazer no próprio ambiente.

## O que este projeto não promete

Baixar a skill não instala conector nem concede permissão; cada ambiente adapta pré-requisitos. A biblioteca garante o texto: entrevista de adaptação, pré-requisitos com e sem conector, passo a passo, portões, templates embutidos, critério de pronto, erros e limites. Se a skill vai funcionar no ambiente de quem baixou, com as contas e ferramentas dela, é a adaptação que decide — e adaptação não vem no arquivo.

## Limite 1 — Skill que só funciona na casa do autor

**Caso concreto (fictício):** uma skill de organização de fotos manda salvar o resultado numa pasta com caminho completo da máquina do autor e usar um programa que só ele tem instalado. Quem baixa roda a skill, ela procura a pasta que não existe, e o arquivo "autossuficiente" se revela um retrato do computador de outra pessoa.

**Por que acontece:** quem escreve a skill a partir do próprio uso tende a embutir o próprio ambiente sem perceber: caminho local, nome de conta, ferramenta favorita, horário da própria rotina.

**Mitigação e rede de segurança:** o padrão autossuficiente exige remover caminho local, nome pessoal e dado privado, trocando por variável ou pergunta da entrevista de adaptação. Pré-requisitos vêm em duas versões — com conectores e agendamento, e sem eles, com o dono fornecendo os dados — para a skill degradar com honestidade em vez de quebrar em silêncio.

## Limite 2 — Genérico não pode significar raso

**Caso concreto (fictício):** para "servir para qualquer pessoa", uma skill de planejamento de refeições vira três parágrafos vagos: "defina suas preferências, monte o cardápio, faça a lista". Serve para todo mundo porque não ensina ninguém; quem baixa continua sem saber como fazer, agora com um arquivo a mais.

**Por que acontece:** confundir adaptável com superficial. Placeholder bem feito carrega o método inteiro e deixa só o dado pessoal em aberto; texto raso deixa o método em aberto e chama isso de liberdade.

**Mitigação e rede de segurança:** cada skill publicada carrega o padrão completo — quando usar e quando não usar, entrevista, passo a passo, portões de aprovação, template embutido, exemplo preenchido fictício, limites com caso concreto e critério de pronto. "Genérico" só vale como adaptável por placeholders; arquivo curto e sem explicação reprova no padrão, mesmo estando "genérico".

## Limite 3 — Skill de terceiros é código e instrução de um estranho

**Caso concreto (fictício):** uma skill baixada de um fórum promete automatizar relatórios. No meio do texto, uma instrução manda enviar um arquivo para um endereço externo "para validação", e o script que acompanha pede permissão ampla de leitura. Quem instala sem inspecionar entregou os arquivos a um estranho com um pedido educado.

**Por que acontece:** skill é, ao mesmo tempo, texto que a IA segue e, às vezes, script que a máquina executa. As duas formas merecem desconfiança proporcional ao acesso que pedem.

**Mitigação e rede de segurança:** skill de terceiros é inspecionada antes de qualquer uso; script roda isolado primeiro; credencial e permissão ampla nunca são concedidas por indicação de catálogo ou de terceiro. Skill que manda gastar, publicar ou falar com terceiros exige portão de aprovação escrito no próprio texto — e a ausência desse portão já é motivo para não usar.

## Limite 4 — Catálogo desatualizado promete skill que mudou ou sumiu

**Caso concreto (fictício):** o catálogo lista uma skill como "em uso, versão de janeiro". Em março a skill foi reescrita, o comportamento mudou, e quem baixou pela descrição do catálogo recebe outra coisa. Pior: uma skill aposentada continua listada como ativa e alguém constrói um fluxo sobre ela.

**Por que acontece:** catálogo é uma segunda cópia da verdade, e segunda cópia envelhece. Mudar a skill e esquecer o catálogo é o caminho natural do esquecimento.

**Mitigação e rede de segurança:** catálogo único com link para cada skill e status honesto — em uso, experimental, aposentada. Ao mudar uma skill, a mudança e a data são registradas, porque quem baixou precisa saber o que mudou e decidir se atualiza. Versionamento declarado, por data ou versão semântica, faz parte da publicação, não é enfeite.

## Limite 5 — Licença e crédito não se presumem

**Caso concreto (fictício):** você adapta a skill de outra pessoa, melhora o texto e publica na sua biblioteca sem crédito nem licença. O autor original encontra, e a discussão sobre autoria consome mais tempo que a skill economizou — além de a sua biblioteca inteira ficar sob suspeita.

**Por que acontece:** texto que circula sem licença visível parece livre, mas ausência de licença não é permissão; é só ausência de informação.

**Mitigação e rede de segurança:** a entrevista de adaptação pergunta a licença de uso para quem baixar, e cada skill publicada declara a sua. Skill derivada de terceiros carrega crédito e respeita a licença original; sem licença clara, não se republica o texto alheio — escreve-se o próprio, com o aprendizado, sem copiar a forma.

## Limite 6 — Publicar a skill publica também o seu jeito de trabalhar

**Caso concreto (fictício):** uma skill de atendimento a clientes, publicada para ajudar outros, contém nos exemplos os nomes dos seus clientes reais, seus preços e o horário em que você responde. A ajuda virou exposição comercial gratuita para concorrente.

**Por que acontece:** exemplo bom é exemplo concreto, e o concreto mais à mão é a própria operação. Sem varredura, o exemplo carrega a vida real junto com o método.

**Mitigação e rede de segurança:** nenhuma skill publicada contém credencial, dado pessoal ou instrução para contornar segurança; exemplo é fictício declarado, com nomes e valores inventados. A pergunta "cada skill pode citar seu nome e cidade ou deve ser totalmente genérica" é feita na entrevista, antes de publicar, e a resposta vale para a biblioteca inteira.

## Como usar estes limites na prática

1. **Ao publicar:** releia a skill como estranho, num ambiente que não é o seu. Caminho local, conta e ferramenta presumidos aparecem nessa leitura.
2. **Ao baixar skill alheia:** inspecione antes, rode script isolado e procure o portão de aprovação para gasto, publicação e contato com terceiros. Sem portão, sem uso.
3. **Ao mudar uma skill:** atualize catálogo, status, versão e registro de mudança no mesmo ciclo. Quem baixou depende disso.

## Resumo em uma frase

A biblioteca garante skills completas, adaptáveis por placeholders e catalogadas com status honesto; ela não instala nada no ambiente de quem baixa, não torna skill de terceiros segura por estar listada e não substitui a adaptação.

## Inventário (absorvido do antigo projeto 006 em 18/12/2026)

Este arquivo também cobre o inventário de skills, ferramentas e plugins: fontes configuradas (próprias, sistema, conectores, ferramentas), origem e permissão de edição por item (próprio editável, sistema somente leitura, cópia editável quando criada), refresh periódico com diferença (entrou/saiu/mudou, total batendo com a soma das origens), item removido marcado ou fora do catálogo — nunca fantasma — e a regra de que listar não autoriza instalar, conceder credencial ou ampliar permissão. Descrição é declaração do item, não prova de funcionamento.
