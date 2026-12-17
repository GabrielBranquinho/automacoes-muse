# Metodologia e dados

Regra de honestidade deste projeto: número só entra se for estrutura contável, regra declarada ou observação registrada. Estimativa é rotulada como estimativa; efeito esperado da literatura não é apresentado como medição local.

| Item | Valor | Natureza |
|---|---|---|
| Campos da ficha | 6 | estrutura |
| Níveis de risco | 3 (baixo/médio/alto) | estrutura |
| Riscos listados no nível médio | 3–5 principais | regra |
| Ciclos máximos de revisão | 3 (padrão) | regra |
| Janela de medição inicial | 7 dias, com revisão datada para manter/simplificar/aposentar | decisão registrada |
| Incidente que originou a trava de sequência | frentes paralelas no mesmo repositório moveram o HEAD durante verificação + limite de taxa interrompeu o verificador | observado |

## Fluxo em gráfico

```mermaid
graph TD
 A[Ordem vaga] --> B{Dispara o portão?}
 B -- não --> C[Executa direto]
 B -- sim --> D[Ficha 6 campos]
 D --> E{Risco}
 E -- baixo --> F[Executa]
 E -- médio --> G[3-5 riscos + executa]
 E -- alto --> H[Análise completa + verificador]
 F --> I[Confere contra pronto quando]
 G --> I
 H --> I
```

## Como medir na sua reprodução
Registre antes/depois do mesmo indicador (tempo, retrabalho, itens concluídos) na mesma janela e com o mesmo critério. Se o indicador não melhorar, o resultado honesto é simplificar ou aposentar — e registrar o motivo.
