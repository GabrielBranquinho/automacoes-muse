# Workflow

1. Regra enxuta permanente ativa para toda resposta.
2. Tarefa pequena: responder direto, sem ler skill.
3. Tarefa média/grande: carregar a skill, executar, validar.
4. Código só entra provando resultado; sem prova, descarta.
5. Medir antes/depois com `MEDICAO.md`.

```mermaid
graph TD
 A[Pedido] --> B{Tarefa média/grande?}
 B -- não --> C[Resposta enxuta direta]
 B -- sim --> D[Skill + validação]
 D --> E[Código provou resultado?]
 E -- não --> F[Descarta]
 E -- sim --> G[Entrega com evidência]
```
