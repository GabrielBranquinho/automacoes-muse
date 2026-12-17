# Metodologia e dados

Regra de honestidade deste projeto: número só entra se for estrutura contável, regra declarada ou observação registrada. Estimativa é rotulada como estimativa; efeito esperado da literatura não é apresentado como medição local.

| Item | Valor | Natureza |
|---|---|---|
| Saídas da análise | JSON + Markdown + frames | estrutura |
| Dimensões do QA | técnica, legenda, avatar/identidade, fundo/transições, ritmo, afirmações | estrutura |
| Amostra pequena | não culpar roteiro sem base: distribuição pode ser o gargalo | regra de interpretação |
| Mudanças por iteração | 1 mudança nomeada vinda da avaliação do vídeo anterior | regra |

## Fluxo em gráfico

```mermaid
graph TD
 A[Referência] --> B[Frames + áudio + metadados]
 B --> C[Timeline mensurável]
 C --> D[Regras de edição]
 D --> E[Produção]
 E --> F{QA gate}
 F -- falha verificável --> E
 F -- passa --> G[Aprovação e publicação]
```

## Como medir na sua reprodução
Registre antes/depois do mesmo indicador (tempo, retrabalho, itens concluídos) na mesma janela e com o mesmo critério. Se o indicador não melhorar, o resultado honesto é simplificar ou aposentar — e registrar o motivo.
