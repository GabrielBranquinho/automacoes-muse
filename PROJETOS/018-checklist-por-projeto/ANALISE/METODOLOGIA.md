# Metodologia e dados

Regra de honestidade deste projeto: número só entra se for estrutura contável, regra declarada ou observação registrada. Estimativa é rotulada como estimativa; efeito esperado não é apresentado como medição local.

| Item | Valor | Natureza |
|---|---|---|
| Colunas do painel | 4 (Feito, Fazer agora, Rotina, Não mexer ainda) | estrutura |
| Clique do dono | só em Fazer agora; rotina nunca pede clique | regra |
| Bloqueado | razão resumida obrigatória embaixo do item | regra |
| Progresso | fundação feita / fundação total planejada | estrutura contável |
| Custo por item | estimativa rotulada, conferida contra consumo real | estimativa |
| Taxa de manutenção | critério objetivo escrito (ex.: 2 semanas estáveis) | decisão registrada |
| Efeito esperado | menos retomada de contexto e menos comando repetido | hipótese a medir, não medição local ainda |

## Fluxo em gráfico

```mermaid
graph LR
 A[Plano completo] --> B[Painel 4 colunas]
 B --> C[Fazer agora: dono clica]
 C --> D[Executa e verifica]
 D --> E[Feito]
 B --> F[Rotina]
 B --> G[Bloqueado + razão]
 G -->|destrava| C
```

## Como medir na sua reprodução
Registre antes/depois do mesmo indicador (tempo do dono por semana no projeto, comandos repetidos, itens concluídos) na mesma janela e com o mesmo critério. Se o indicador não melhorar, o resultado honesto é simplificar ou aposentar — e registrar o motivo.
