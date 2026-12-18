# WORKFLOW — Script na frente, agente supervisiona

Este arquivo descreve o fluxo completo, etapa por etapa, com entrada e saída de cada uma: da lista de superfícies que hoje o agente lê em rotina até o registro do desfecho de cada despertar. Serve para quem vai implantar o desenho e quer saber onde cada decisão mora — o que é do script, o que é do agente e o que é do dono. A regra resumida: **script coleta e compara por regra fixa e cala sem novidade; agente acorda só com fato coletado e julga; dono aprova o que é gasto, comercial ou sensível.**

## Visão do fluxo

```text
superfícies + regras fixas + fonte de verdade
        │
        ▼
script de coleta (agendado) ── sem novidade ──► silêncio, zero tokens, registro da passagem
        │
        ├── novidade/divergência ──► acorda o agente com o fato
        └── falha de leitura ──────► acorda o agente dizendo o que falhou
                                            │
                                            ▼
                              agente confere na via oficial, julga,
                              age na autonomia combinada ou pede aprovação,
                              registra o desfecho
                                            │
        superfície nova ──► entra na coleta no mesmo ciclo, com linha de base
        auditoria periódica ──► agente relê as regras contra as superfícies reais
```

## Etapa 1 — Inventário: o que o agente lê hoje

- **Entrada:** as rotinas de monitoramento/conferência existentes e a lista de superfícies lidas em cada uma (páginas, arquivos, planilhas, formulários, perfis, endpoints).
- **Trabalho:** para cada superfície, escrever a pergunta que a passagem realmente responde. Se a pergunta é mecânica ("o número bate?", "o texto continua lá?", "a contagem mudou?", "está no ar?"), ela é candidata a regra fixa. Se é julgamento ("o texto está bom?", "vale a pena?"), continua leitura do agente.
- **Saída:** tabela de superfícies com a pergunta de cada uma e a classificação regra fixa × julgamento. Superfície de julgamento fora da coleta fica declarada aqui, com a cadência da leitura do agente — nunca escondida dentro do script.

## Etapa 2 — Regra fixa e fonte de verdade por superfície

- **Entrada:** as superfícies classificadas como regra fixa.
- **Trabalho:** definir, para cada uma, o tipo de comparação (texto que precisa existir, número igual ao esperado, contagem comparada com a passagem anterior, superfície no ar), o valor esperado e **onde ele mora** — a fonte de verdade única, com dono e regra de alteração. Tolerância, quando existir, é declarada com número; "mais ou menos igual" não é regra.
- **Saída:** configuração preenchida a partir de [`CONFIG.example.yaml`](CONFIG.example.yaml), com cada superfície, regra, esperado e fonte de verdade. Valor esperado em mais de um lugar é defeito desta etapa: um lugar só.

## Etapa 3 — Script de coleta e modo seco

- **Entrada:** configuração da etapa 2 e o modelo [`TEMPLATES/coleta-modelo.py`](TEMPLATES/coleta-modelo.py).
- **Trabalho:** adaptar o script aos placeholders (fontes, padrões de extração, arquivo de estado, comando de despertar se houver) e provar as três saídas em modo seco, sobre dados fictícios: silêncio sem mudança, novidade com fato na divergência, falha de leitura tratada como novidade. O autoteste embutido (`--check`) cobre as três; o modo seco sobre a configuração real confirma que nada é gravado nem acordado durante o teste.
- **Saída:** script adaptado sem placeholder nem credencial, com as três saídas provadas. Script que imprime "tudo bem" em passagem sem novidade reprova nesta etapa.

## Etapa 4 — Linha de base e agendamento

- **Entrada:** script provado e cadência escolhida por superfície ou para a coleta inteira.
- **Trabalho:** primeira passagem real registra os valores encontrados como linha de base e sai em silêncio — sem isso, a estreia "descobre" tudo de uma vez e acorda o agente com falso alarme completo. Depois, agendar (hook, cron ou agendador da plataforma) ligando a saída ao despertar: saída vazia não acorda ninguém; saída com fato acorda com o fato anexado; código de saída distingue novidade de falha de leitura.
- **Saída:** coleta agendada, linha de base registrada e caminho de despertar testado com uma mudança fictícia controlada (mudar um valor de teste e ver o agente acordar com o fato certo; desfazer e ver o silêncio voltar).

## Etapa 5 — Passagem silenciosa (o caso comum)

- **Entrada:** disparo do agendamento.
- **Trabalho:** o script lê cada superfície, compara pela regra e classifica: igual, diferente ou ilegível. Tudo igual: nenhuma saída, nenhum modelo chamado, zero tokens. O registro da passagem (horário, superfícies conferidas, resultado silêncio) fica no arquivo de registro privado — silêncio para o agente não significa ausência de evidência.
- **Saída:** registro de passagem em silêncio. É esta etapa, repetida, que paga o desenho: monitoramento mantido sem leitura completa do agente.

## Etapa 6 — Despertar com fato (novidade, divergência ou falha)

- **Entrada:** saída do script com pelo menos um fato: divergência (esperado × encontrado), mudança de contagem (passagem anterior × encontrado) ou falha de leitura (o que não foi possível ler e por quê).
- **Trabalho do agente, nesta ordem:** (1) ler o fato coletado; (2) conferir na superfície pela via oficial antes de concluir — o script coletou, quem confirma é o agente, porque extração pode ter lido o campo errado; (3) decidir o significado (erro na superfície, fonte de verdade desatualizada, mudança legítima, indisponibilidade); (4) agir dentro da autonomia combinada ou pedir aprovação específica — gastar, publicar, responder terceiros e corrigir superfície pública seguem os portões do dono; (5) registrar o desfecho com o fato, a conferência e a decisão.
- **Saída:** desfecho registrado. Divergência contra valor esperado persiste nas passagens seguintes até o desfecho existir (corrigir a superfície ou atualizar a fonte com registro); mudança de contagem já entregue atualiza a linha de base e não acorda de novo pelo mesmo fato; falha repetida na mesma superfície vira correção da coleta ou declaração de superfície fora — nunca ruído aceito.

## Etapa 7 — Superfície nova entra no mesmo ciclo

- **Entrada:** criação de página, perfil, formulário, arquivo ou endpoint novo que importa para o monitoramento.
- **Trabalho:** quem cria a superfície, no mesmo ciclo da criação: adiciona a superfície à configuração do script com a regra fixa dela, registra a linha de base na primeira coleta e anota no registro. Se a superfície não aceita coleta por script (login interativo, captcha, só imagem), ela entra na lista de superfícies fora da coleta, com caminho alternativo e cadência declarados.
- **Saída:** superfície nova sob vigilância desde o nascimento — ou fora dela por declaração explícita, nunca por esquecimento. É nesta etapa que o desenho evita o furo clássico: monitoramento cego justamente para o que acabou de nascer.

## Etapa 8 — Auditoria periódica dos scripts

- **Entrada:** cadência de auditoria combinada (por exemplo, mensal ou junto da revisão geral do sistema) e o registro acumulado de passagens, despertares e falhas.
- **Trabalho do agente:** reler cada regra contra a superfície real — formato mudou e a extração quebrou ou passou a ler outro campo; valor esperado ficou velho; superfície saiu do ar, mudou de endereço ou nasceu outra fora da lista; taxa de silêncio e de falha fazem sentido ou indicam regra morta. Formato mudou, script corrige, com a correção registrada; regra que não serve mais sai com razão registrada.
- **Saída:** registro de auditoria com o que foi conferido, o que mudou nos scripts e o que ficou pendente. Script sem auditoria apodrece em silêncio — e silêncio falso é exatamente o defeito que este desenho existe para evitar.

## Exemplo do fluxo inteiro (fictício)

Loja, valores e tempos inventados. Uma loja fictícia de bicicletas inventaria quatro superfícies lidas todo dia pelo agente (etapa 1) e classifica as quatro como regra fixa (etapa 2): preço do item "revisão completa" igual a R$ 180 da fonte de verdade local; itens abaixo do estoque mínimo igual a 0; respostas do formulário de pedidos comparadas com a passagem anterior; página de status do fornecedor contendo "operacional". O script adaptado prova as três saídas em modo seco (etapa 3), registra a linha de base em silêncio e entra no agendamento diário das 8h (etapa 4). Num mês fictício de 30 passagens, 26 são silenciosas (etapa 5) e 4 acordam o agente (etapa 6): preço em R$ 195 contra R$ 180 — conferido na página, correção aprovada pelo dono por ser preço público; 2 itens abaixo do mínimo — lista de reposição preparada; 4 pedidos novos — lidos e resumidos; página de status ilegível por tempo limite — conferida pela via oficial e registrada como indisponibilidade, não como "tudo bem". No meio do mês, um perfil novo numa rede social entra na configuração no mesmo ciclo da criação (etapa 7). No fim do mês, a auditoria (etapa 8) confere as cinco regras contra as superfícies reais e registra: nenhuma extração quebrada, uma fonte de verdade atualizada com registro (o preço novo, depois da aprovação), contagem do mês fechando em 26 + 3 + 1 = 30 passagens.

## Limites do fluxo

- O fluxo só enxerga o que a regra fixa sabe perguntar: mudança real fora da regra passa em silêncio até a auditoria ou uma leitura completa ocasional. Silêncio é "a regra não detectou mudança", nunca certificado de saúde.
- Superfície que não aceita coleta legítima por script fica fora do fluxo automático, declarada na etapa 1/7 com caminho alternativo; o fluxo não contorna login, captcha nem limite de uso de plataforma.
- Despertar não é autorização: a etapa 6 mantém os portões do dono para gastar, publicar, responder terceiros e corrigir superfície pública, mesmo com fato urgente na mão.

Detalhe de cada limite, com caso concreto e mitigação, em [`LIMITACOES.md`](LIMITACOES.md); critério de pronto item a item em [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md).
