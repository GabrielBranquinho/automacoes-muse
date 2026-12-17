# Estimativa de economia — configurações aplicadas em 16/12/2026

## Método honesto

Não medimos token por rotina; o consumo exato por execução não é exposto.
Inventar esse número seria falso. A estimativa usa dois proxies verificáveis:

1. **Acordadas de agente por dia** — cada execução agendada acorda um agente
   que lê contexto, instruções e fontes antes de fazer qualquer coisa.
   Acordada eliminada é custo fixo eliminado, mesmo quando a rotina voltaria
   vazia ("nada novo").
2. **Bytes de contexto fixo por turno** — arquivos de instrução/memória que
   entram em toda conversa, medidos com `wc -c` antes e depois.

Economia em token é proporcional a esses proxies, não igual a eles: uma
acordada que encontra novidade e executa trabalho real custa mais que uma
que volta vazia. Por isso os percentuais abaixo são de acordadas e de
bytes — nunca apresentados como "tokens economizados".

## Acordadas por dia, rotina a rotina

| Rotina | Antes | Depois | Mudança |
|---|---:|---:|---|
| Central de Monitoramento (painel) | 4 (6h) | 1 | Diária por decisão do usuário; a regra "menor intervalo entre automações" foi revogada depois de recalcular o painel para 2h por causa de um monitor de e-mail |
| Monitores de e-mail (2 rotinas separadas, 2h) | 24 | 12 | Fundidos numa vistoria só (dois assuntos, uma leitura) |
| — buscas reais de e-mail dentro das vistorias | 24 | 8 | Regra anti-colisão: vistoria a menos de 45 min da triagem de vagas pula a busca, porque a triagem já lê o e-mail na mesma janela |
| Comentários de rede social (3h) | 8 | 1 | 2x/dia: uma execução própria + uma fundida na rotina do story, que já existia |
| Inventário de skills | 1 | ~0,14 | Diário → semanal; catálogo quase não muda de um dia para outro |
| Seguir contas do nicho | 1 | 0 | Fundido na produção diária de conteúdo, depois da entrega do pacote |
| Story diário | 1 | 1 | Sem mudança (absorveu os comentários) |
| Produção diária de conteúdo | 1 | 1 | Sem mudança (absorveu seguir contas) |
| Triagem de vagas (6h) | 4 | 4 | **Não cortada** — ver abaixo |
| Auditoria diária | 1 | 1 | **Não fundida** — ver abaixo |
| **Total destas rotinas** | **45** | **~21** | **−53% de acordadas** |

```mermaid
xychart-beta
    title "Acordadas de agente por dia (rotinas listadas)"
    x-axis ["Antes", "Depois"]
    y-axis "Acordadas/dia" 0 --> 50
    bar [45, 21]
```

Ressalva das vistorias que pulam a busca: a acordada ainda acontece, mas
encerra sem buscar nem ler e-mail — custa só a leitura das instruções, não
a análise. Por isso a tabela separa acordadas (12) de buscas reais (8).

Corte anterior, do modelo híbrido de 15/12/2026, fora da tabela acima:
análise contínua diária, consolidação diária e auditores em modo sombra
desligados (−3 acordadas/dia), substituídos por superanálise mensal.

## Contexto fixo por turno

Arquivos de instrução/memória injetados em toda conversa:

| Arquivo | Antes (bytes) | Depois (bytes) | Mudança |
|---|---:|---:|---|
| Princípios (SOUL) | 15.861 | 15.861 | Intacto, byte a byte — é o documento normativo |
| Identidade | 8.034 | 6.065 | −24,5% — saiu só o que repetia os princípios |
| Memória de longo prazo | 26.582 | 25.286 | −4,9% — compressão com fatos preservados; detalhe vive nos arquivos de tema |
| **Total por turno** | **50.477** | **47.212** | **−3.265 bytes (−6,5%) em todo turno, em todo chat** |

Regra do corte: contexto grande existe para especificar a resposta num chat
novo; só sai duplicação entre arquivos, nunca regra ou fato vigente.

## O que não foi cortado, e por quê

- **Triagem de vagas a cada 6h** — é a rotina mais pesada e também a que
  produz o objetivo principal (emprego). Cortar cadência economizaria na
  rotina errada. Barateamento interno (dedup antes de navegar, leitura
  enxuta, relatório só com evento) sim; cadência, não.
- **Auditoria diária separada do painel** — fundir economizaria a releitura
  das mesmas fontes, mas a mesma execução passaria a auditar o próprio
  trabalho. Independência de verificação vale mais que a releitura.
  Meio-termo adotado: a auditoria lê o retrato salvo pelo painel e só volta
  às fontes onde houver divergência ou item de privacidade.
- **Produção diária de conteúdo** — cadência é o próprio experimento;
  o que dava para fundir nela (seguir contas) foi fundido.

## Riscos e perdas aceitas, por item

| Mudança | Perda aceita | Risco |
|---|---|---|
| Painel diário | Painel pode estar até ~24h defasado | Baixo: dado urgente chega pelo chat da rotina, não pelo painel |
| E-mail fundido + anti-colisão | Aviso pode atrasar até a próxima vistoria/triagem | Baixo: janela coberta pela triagem; prazo de teste continua monitorado |
| Comentários 2x/dia | Resposta a comentário demora horas | Baixo no tamanho atual da conta; revisar se crescer |
| Inventário semanal | Catálogo até 7 dias defasado | Nenhum prático |
| Seguir contas fundido | Se a produção travar, o follow do dia atrasa | Baixo: executa antes se a produção estiver bloqueada |
| Contexto enxuto | Nenhuma, se só saiu duplicação | Médio se fato vigente sair junto — mitigado com backup e conferência item a item |

## Como medir de verdade depois

1. **Consumo do pacote em janelas equivalentes** — comparar % do pacote
   consumido em 7 dias antes × 7 dias depois, descontando dias de
   construção intensa (espaço novo, projeto novo), que são custo de
   investimento, não de rotina.
2. **Retrabalho** — correções/repetições pedidas por semana (ver
   `../MEDICAO.md`). Se subir, a economia foi falsa.
3. **Tamanho de resposta** em pergunta simples, mesma amostragem.
4. **Novidades perdidas** — qualquer evento que uma rotina cortada teria
   pegado e não pegou invalida o item correspondente, não o pacote inteiro.

Critério: economia só é declarada real com consumo menor **e** retrabalho
estável. Antes disso, isto é estimativa por proxy — declarada como tal.
