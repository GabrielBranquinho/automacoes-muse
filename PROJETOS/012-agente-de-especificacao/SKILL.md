---
name: agente-especificacao
description: Portão de especificação antes de delegar, escrever externamente ou abrir múltiplas frentes: ficha de 6 campos, risco por níveis, travas de sequência e verificação independente.
---

# Agente de Especificação — portão antes da execução

## Problema
Agente capaz executando ordem vaga produz retrabalho: critério de aceite difuso ('perfeito'), frentes paralelas disputando o mesmo recurso, escopo crescendo durante validação e ordem sem prioridade nem condição de parada. O defeito não é execução — é coordenação.

## Solução
Um papel (não um agente permanente) exercido pelo coordenador antes da execução: transformar a ordem curta numa ficha de 6 campos, classificar risco em 3 níveis, aplicar travas automáticas e fechar conferindo item a item contra o critério de pronto.

## Regras
- Ficha: resultado, fora do escopo, pronto quando (mensurável), ordem, limite, se bloquear.
- Mesmo recurso (repositório, conta, arquivo, provedor) = sempre sequencial.
- Quem faz não verifica: implementador e verificador são papéis diferentes.
- Escopo novo durante validação entra na fila; exceção só consciente e declarada.
- Baseline congelado não se troca no meio da medição sem registrar motivo e efeito.
- Bloqueio (aprovação negada, 429, 403, login) é parada declarada, sem retry nem rota alternativa.
- Risco alto (dinheiro, publicação, exclusão, credenciais, dado pessoal): análise completa + verificador antes do irreversível.
- Cada risco relevante: falha, causa, prevenção, detecção, plano A, plano B, parada.
- Loop de revisão com limite prévio (padrão até 3 ciclos); atingiu critério ou limite, entrega com estado declarado.
- Não aplicar a pergunta simples ou tarefa única reversível: portão em tudo vira burocracia.

## Fluxo
1. Ordem curta do usuário
2. Dispara o portão? (delegação / escrita externa / múltiplas frentes / critério vago / escopo novo em validação)
3. Ficha de 6 campos preenchida pelo contexto
4. Risco classificado: baixo / médio / alto
5. Execução sequencial no mesmo recurso
6. Verificação independente (quem faz não verifica)
7. Relatório contra 'pronto quando': confirmado / divergente / não verificável

## Limites
Custo: uma ficha por tarefa que dispara o portão. Se não reduzir retrabalho, bloqueios e perguntas tardias na janela de medição, simplificar ou aposentar — a skill tem data de revisão, não é dogma.
