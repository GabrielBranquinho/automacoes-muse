# Workflow

1. Pedido chega
2. Roteadora identifica a ferramenta pelo tipo de saída
3. Carrega só a skill daquela ferramenta
4. Regras comuns valem para todas
5. Conferir o resultado renderizado/executado
6. Entregar com estado declarado

```mermaid
graph TD
 P[Pedido] --> R[Roteadora]
 R --> A[Infográfico 9:16]
 R --> B[Conto narrado]
 R --> C[Design visual]
 R --> D[Motion / GSAP / Remotion]
 R --> E[Teste de página]
 R --> F[n8n local]
```
