# Workflow

1. Escrever o plano completo do projeto até o objetivo final, discriminado
2. Derivar o painel: Feito, Fazer agora, Rotina, Não mexer ainda (com razão)
3. Estimar custo por item e definir o critério objetivo de taxa de manutenção
4. Dono clica nos itens de Fazer agora; clique registra autorização com data
5. Agente executa um de cada vez, verifica e move para Feito com evidência
6. Rotina roda no ritmo próprio e reporta em lote, sem pedir clique
7. Bloqueado destrava quando a razão some e migra para Fazer agora
8. Critério de manutenção atingido: declarar, congelar o desenho, manter rotina

```mermaid
graph LR
 A[Plano completo] --> B[Painel 4 colunas]
 B --> C[Fazer agora: dono clica]
 C --> D[Agente executa e verifica]
 D --> E[Feito]
 B --> F[Rotina sem clique]
 B --> G[Não mexer ainda + razão]
 G -->|razão some| C
 E --> H{Taxa de manutenção?}
 H -- sim --> I[Congela desenho]
```
