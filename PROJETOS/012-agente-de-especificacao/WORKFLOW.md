# Workflow

1. Ordem curta do usuário
2. Dispara o portão? (delegação / escrita externa / múltiplas frentes / critério vago / escopo novo em validação)
3. Ficha de 6 campos preenchida pelo contexto
4. Risco classificado: baixo / médio / alto
5. Execução sequencial no mesmo recurso
6. Verificação independente (quem faz não verifica)
7. Relatório contra 'pronto quando': confirmado / divergente / não verificável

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
