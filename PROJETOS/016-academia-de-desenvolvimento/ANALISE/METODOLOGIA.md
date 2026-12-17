# Metodologia e dados

Regra de honestidade deste projeto: número só entra se for estrutura contável, regra declarada ou observação registrada. Estimativa é rotulada como estimativa; efeito esperado da literatura não é apresentado como medição local.

| Item | Valor | Natureza |
|---|---|---|
| Custo dos cursos da trilha | R$ 0 (regra, não amostra) | regra |
| Plataformas aceitas | oficiais dos produtores de conteúdo | regra |
| Revisão do catálogo | mensal + ao concluir curso | regra |
| Campos do cartão | nome, plataforma, idioma, duração, porquê, o que destrava | estrutura |
| Estados de progresso | 3 | estrutura |

## Fluxo em gráfico

```mermaid
graph LR
 A[Especialização] --> B[Plataformas oficiais]
 B --> C[Verificar gratuidade/idioma/duração]
 C --> D[Trilha ordenada]
 D --> E[Próximo passo no topo]
 E --> F[Revisão mensal] --> B
```

## Como medir na sua reprodução
Registre antes/depois do mesmo indicador (tempo, retrabalho, itens concluídos) na mesma janela e com o mesmo critério. Se o indicador não melhorar, o resultado honesto é simplificar ou aposentar — e registrar o motivo.
