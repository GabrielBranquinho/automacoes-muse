# Estimativa de economia por proxy — Eficiência de token

## Para que serve, em linguagem simples

Este arquivo ensina a **estimar economia quando o token exato não é visível**. Em muitas plataformas, quem usa o agente não enxerga o consumo por rotina nem por turno; inventar esse número seria falso. A saída honesta é medir dois proxies verificáveis — coisas que dá para contar na fonte — e declarar a estimativa como estimativa, nunca como "tokens economizados".

Os dois proxies são: **acordadas de agente por dia** (cada execução agendada acorda um agente que lê contexto, instruções e fontes antes de fazer qualquer coisa, mesmo quando volta vazia dizendo "nada novo") e **bytes de contexto fixo por turno** (arquivos de instrução e memória que entram em toda conversa, medidos com ferramenta de contagem antes e depois). Acordada eliminada é custo fixo eliminado; byte que sai do contexto fixo sai de todo turno, em todo chat.

Economia em token é **proporcional** a esses proxies, não igual a eles: uma acordada que encontra novidade e executa trabalho real custa mais que uma que volta vazia. Por isso todos os percentuais deste método são de acordadas e de bytes — e a decisão de declarar economia real exige ainda retrabalho estável, como manda [`METODOLOGIA.md`](METODOLOGIA.md).

## Como montar a estimativa, passo a passo

1. **Listar as rotinas agendadas uma a uma**, com a cadência de cada uma convertida em acordadas por dia (a cada 6 horas são 4 por dia; semanal é cerca de 0,14 por dia). Rotina fundida em outra conta uma vez só, na rotina que a absorveu.
2. **Separar acordada de trabalho real dentro dela.** Quando uma vistoria pula a busca porque outra rotina já leu a mesma fonte na mesma janela, a acordada ainda acontece, mas encerra sem analisar: a tabela separa acordadas de buscas reais, para não contar economia duas vezes.
3. **Somar antes e depois com a conta fechando.** O total é a soma das linhas; linha sem mudança entra nos dois lados, para o denominador ser o mesmo conjunto de rotinas. Corte antigo, fora do conjunto listado, é declarado fora da tabela, não somado em silêncio.
4. **Medir o contexto fixo arquivo a arquivo**, antes e depois, com a mesma ferramenta de contagem. Só sai duplicação entre arquivos, nunca regra ou fato vigente: contexto grande existe para especificar a resposta num chat novo.
5. **Declarar o que não foi cortado, e por quê.** Cortar a rotina que produz o objetivo principal economiza no lugar errado; fundir a auditoria com quem ela audita destrói a independência da verificação. O que fica, fica com razão escrita.
6. **Registrar perda aceita e risco por item.** Painel menos frequente pode estar defasado; aviso fundido pode atrasar até a próxima vistoria. Perda aceita sem risco nomeado vira surpresa depois.
7. **Medir de verdade depois:** consumo do pacote em janelas equivalentes (7 dias antes × 7 dias depois, descontando dias de construção intensa, que são investimento, não rotina), retrabalho por semana, tamanho de resposta em pergunta simples com a mesma amostragem e novidades perdidas. Economia só é declarada real com consumo menor **e** retrabalho estável; antes disso, é estimativa por proxy, declarada como tal.

## Exemplo preenchido (fictício)

Rotinas, arquivos e números inventados para mostrar as contas fechando; não são dados de ninguém nem medição real. Situação: uma papelaria fictícia usa o agente para painel de estoque, e-mail de fornecedores, comentários da loja, inventário de produtos e relatório semanal.

### Acordadas por dia, rotina a rotina

| Rotina fictícia | Antes | Depois | Mudança |
|---|---:|---:|---|
| Painel de estoque (a cada 6h) | 4 | 1 | Diário: dado urgente chega pelo chat da rotina, não pelo painel |
| Vistorias de e-mail de fornecedores (2 rotinas) | 12 | 6 | Fundidas numa vistoria só: dois assuntos, uma leitura |
| — buscas reais dentro das vistorias | 12 | 4 | Anti-colisão: vistoria perto do relatório que já lê o e-mail pula a busca |
| Respostas a comentários da loja | 8 | 2 | Duas vezes ao dia, uma delas fundida na rotina que já existia |
| Inventário de produtos | 1 | ~0,14 | Diário vira semanal: catálogo quase não muda de um dia para outro |
| Conferência de preços | 2 | 0 | Fundida no painel diário, que já lê a mesma fonte |
| Relatório semanal de vendas | ~0,14 | ~0,14 | Sem mudança: semanal é cerca de 0,14 por dia, e é a rotina que produz a decisão da semana |
| **Total destas rotinas** | **27,14** | **9,28** | **queda de cerca de 17,9 acordadas por dia** |

Conta, somando só as linhas de rotina (a linha de buscas reais é detalhe da vistoria e não entra na soma): antes, 4+12+8+1+2+0,14 = **27,14 acordadas por dia**; depois, 1+6+2+0,14+0+0,14 = **9,28 acordadas por dia**. A queda é de 17,86 acordadas por dia, cerca de 17,9, ou seja, cerca de 66% das acordadas do conjunto listado (17,86 de 27,14). Percentual de acordadas, não de tokens.

Ressalva das vistorias que pulam a busca: a acordada ainda acontece, mas encerra sem buscar nem ler e-mail — custa só a leitura das instruções, não a análise. Por isso a tabela separa acordadas (6) de buscas reais (4).

### Contexto fixo por turno

| Arquivo fictício | Antes (bytes) | Depois (bytes) | Mudança |
|---|---:|---:|---|
| Princípios de funcionamento | 12.000 | 12.000 | Intacto, byte a byte: é o documento normativo |
| Identidade do agente | 6.000 | 4.500 | Saiu só o que repetia os princípios |
| Memória de longo prazo | 20.000 | 19.000 | Compressão com fatos preservados; detalhe vive nos arquivos de tema |
| **Total por turno** | **38.000** | **35.500** | **queda de 2.500 bytes, cerca de 6,6%, em todo turno** |

Conta: 12.000+6.000+20.000 = 38.000; 12.000+4.500+19.000 = 35.500; 2.500 de 38.000 são cerca de 6,6%.

### O que não foi cortado no exemplo, e por quê

- **Relatório semanal de vendas (~0,14 acordada por dia nos dois lados):** é a rotina que produz a decisão principal da papelaria fictícia. Baratear por dentro (ler só o que mudou, relatar só com evento) sim; cortar cadência, não.
- **Conferência independente separada do painel:** fundir economizaria reler as mesmas fontes, mas a mesma execução passaria a conferir o próprio trabalho. Independência de verificação vale mais que a releitura; o meio-termo é a conferência ler o retrato salvo pelo painel e só voltar às fontes onde houver divergência.

### Perdas aceitas no exemplo

| Mudança | Perda aceita | Risco |
|---|---|---|
| Painel diário | Painel pode estar até cerca de 24h defasado | Baixo: dado urgente chega pelo chat da rotina |
| E-mail fundido + anti-colisão | Aviso pode atrasar até a próxima vistoria | Baixo: janela coberta pela rotina que já lê o e-mail |
| Comentários 2x/dia | Resposta demora horas | Baixo no tamanho atual; revisar se a loja crescer |
| Inventário semanal | Catálogo até 7 dias defasado | Nenhum prático |
| Contexto enxuto | Nenhuma, se só saiu duplicação | Médio se fato vigente sair junto: mitigado com cópia de segurança e conferência item a item |

## Registro histórico (rotulado)

A estimativa original deste projeto foi montada sobre as rotinas e os arquivos de instrução reais do ambiente do autor, com tabela rotina a rotina e bytes medidos na época. Esses números são registro histórico daquele ambiente, não resultado esperado de quem reproduz o método, e por isso não são copiados para cá: quem instala lista as próprias rotinas, mede os próprios bytes e fecha as próprias contas, como no exemplo fictício acima. O que se reproduz é o método — proxy declarado, conta fechando, o que não cortar com razão escrita —, não o percentual alheio.

## Limites desta estimativa

- **Proxy não vira token por multiplicação.** Sem consumo observável, qualquer conversão para "tokens economizados" é invenção com cara de conta.
- **Acordada vazia e acordada com trabalho custam diferente.** O proxy conta as duas igual; por isso ele estima direção e ordem de grandeza, e a confirmação vem do consumo em janelas equivalentes com retrabalho estável.
- **Novidade perdida invalida o item.** Qualquer evento que uma rotina cortada teria pegado e não pegou derruba a economia daquele item, mesmo que o total continue bonito.
