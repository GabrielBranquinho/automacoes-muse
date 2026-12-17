# Metodologia e dados

Ver `ESTUDO_DE_CASO.md` e `MEDICAO.md` neste projeto. Indicadores honestos: tamanho médio de resposta e retrabalho (correções pedidas). Token exato nem sempre é visível ao usuário — não inventar.

```mermaid
graph LR
 A[Regra enxuta] --> B[Resposta menor]
 C[Skill condicional] --> D[Validação sem custo fixo]
 B --> E[Menos leitura e retrabalho]
 D --> E
```
