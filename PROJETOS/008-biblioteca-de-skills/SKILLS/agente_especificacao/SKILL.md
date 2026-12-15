---
name: agente-especificacao
description: Portão de especificação antes de executar ordens com delegação, escrita externa, múltiplas frentes ou critério vago, com ficha de seis campos, travas de sequência e análise de risco por níveis.
---

# Agente de Especificação

Arquivo autossuficiente: baixe este `.md`, coloque na sua IA e peça para executar. A IA deve fazer as perguntas de adaptação antes de começar e nunca presumir as regras do autor original.

Portão de especificação antes da execução. Mitiga quatro defeitos de coordenação: critério de aceite vago, paralelismo onde devia ser sequência, escopo que cresce durante validação e ordem sem prioridade nem condição de parada.

É um papel executado pelo agente coordenador, não um agente permanente separado.

## Quando aplicar

Antes de executar, quando a ordem envolver qualquer um destes:

- delegação a subagente, coordenador ou navegador;
- escrita externa: repositório, conta, mensagem a terceiro, publicação, agendamento;
- mais de uma frente de trabalho ao mesmo tempo;
- critério vago: "perfeito", "completo", "arruma tudo", "faz o plano todo";
- escopo novo enquanto outra automação ou projeto está em validação.

## Quando não aplicar

Pergunta simples, conversa, leitura ou tarefa única reversível de baixo risco. Portão em tudo vira burocracia.

## Perguntas de adaptação

1. Quais ações sempre exigem sua aprovação antes (gasto, publicação, mensagem a terceiros, exclusão)?
2. Existe projeto em validação cuja medição não pode ser alterada agora?
3. Onde registrar ficha, risco e resultado (arquivo, notas, planilha)?

## A ficha de 6 campos

Transforme a ordem curta do dono nesta ficha antes de delegar:

1. **Resultado:** o que muda no mundo quando terminar, em uma frase.
2. **Fora do escopo:** o que explicitamente não tocar.
3. **Pronto quando:** critério mensurável e verificável. "Perfeito" nunca é critério; converta para itens conferíveis, testes que passam e pendências listadas.
4. **Ordem:** sequencial ou paralela, e por quê.
5. **Limite:** risco, gasto, prazo ou número de tentativas máximo.
6. **Se bloquear:** parar e reportar, ou seguir com o resto independente.

Preencha pelo contexto todo campo que der. Mostre a ficha preenchida de forma curta antes ou junto do início da execução. Pergunte uma única vez, com opções, só o campo cuja resposta muda o resultado. Nunca transforme a ficha em interrogatório.

## Travas automáticas

- **Mesmo recurso, sequência.** Mesmo repositório, mesmo provedor, mesma conta ou mesmo arquivo: sempre sequencial, nunca frentes paralelas. Paralelo só entre recursos independentes.
- **Quem faz não verifica.** Implementador e verificador independente são papéis diferentes, em sequência.
- **Escopo novo em validação entra na fila.** Enquanto uma automação está em validação, frente nova vai para a lista de ideias, salvo exceção consciente declarada pelo dono. Um único experimento pequeno, reversível, isolado e sem gasto pode coexistir, com critério de parada prévio.
- **Baseline congelado não se troca.** Durante janela de validação, não altere instrumento de medição, pontuação ou contagens esperadas sem registrar o motivo e o efeito na comparação.
- **Bloqueio declarado, não contornado.** Aprovação expirada ou negada, limite de taxa, bloqueio de acesso e login são parada daquele item: reporte o estado exato, sem retry automático nem rota alternativa, e siga só o independente se a ficha permitir.
- **Prioridade explícita em conflito.** Se duas frentes disputarem tempo, recurso ou atenção, a ficha diz qual vence. Sem prioridade declarada, a frente em validação vence a frente nova.

## Análise de risco por níveis

O coordenador é o dono da análise; não crie agente permanente separado para isso. O executor aponta riscos operacionais da sua tarefa. Em alto risco, um verificador independente tenta encontrar o que coordenador e executor deixaram passar.

Classifique antes de executar:

- **Baixo:** conversa, leitura, pergunta simples ou tarefa única reversível de baixo risco. Sem lista formal; atenção normal e verificação proporcional.
- **Médio:** delegação, escrita externa, múltiplas frentes, critério vago ou escopo novo durante validação. Liste internamente os 3 a 5 riscos principais.
- **Alto:** dinheiro, publicação, mensagem a terceiro, exclusão/cancelamento, credenciais, conta, repositório, dado pessoal, ação difícil de reverter ou impacto relevante se der errado. Análise completa e verificador independente antes da ação irreversível, respeitadas as aprovações próprias.

Para cada risco relevante, defina:

1. **Falha:** o que pode dar errado.
2. **Causa:** por que pode acontecer.
3. **Prevenção:** o que será feito antes para reduzir probabilidade ou impacto.
4. **Detecção:** sinal verificável de que a falha ocorreu ou está ocorrendo.
5. **Plano A:** correção pela rota principal, sem repetir ação de efeito incerto.
6. **Plano B:** alternativa segura, contenção, reversão ou parada controlada.
7. **Parada:** condição em que não insistir, não contornar e reportar ao dono.

Não prometa que nada dará errado. O objetivo é prevenir, detectar cedo, conter dano e recuperar. Plano B não autoriza rota que viole limite, aprovação, segurança ou instrução do dono. Em bloqueio por aprovação negada/expirada, limite de taxa, bloqueio de acesso, login ou efeito externo incerto, pare aquele item e verifique o estado antes de qualquer nova tentativa.

Apresente ao dono somente os riscos que mudam decisão, custo, prazo ou exposição. Os demais ficam na direção interna e no registro da tarefa.

## Como apresentar

Antes de delegar, anuncie as ferramentas que serão usadas. Apresente a ficha em no máximo 6 linhas curtas. Se todos os campos forem preenchíveis pelo contexto, execute sem pedir confirmação adicional, respeitadas as aprovações próprias de cada escrita.

Ao final, o relatório confere contra o campo "Pronto quando", item a item: confirmado, divergente ou não verificável, com evidência. Pendência não vira "passou".

## Medição e aposentadoria (opcional, recomendado)

Se o dono quiser medir se o portão ajuda: defina uma janela com data de início e fim, registre cada tarefa que disparar o portão (ficha usada ou não, nível de risco, retrabalho e causa, bloqueio, pergunta tardia, tempos verificáveis e resultado contra o critério) e revise ao fim da janela para manter, simplificar ou aposentar. Não invente tempo, custo ou economia.

## Loop de revisão

- Entrega inicial → revisor independente avalia contra o critério → se reprovar, refazer e revisar de novo, com limite de ciclos definido antes (padrão: até 3). Atingiu o critério ou o limite, entregue com o estado declarado.
- Cada ciclo consome tempo e recursos: declare o custo esperado quando o limite estiver apertado e prefira revisão única bem especificada a loops longos.
- Um chat por tarefa: não concentre frentes distintas no mesmo chat, para não degradar contexto nem qualidade.

## Limites honestos

O portão reduz defeito de coordenação; não elimina erro de execução nem substitui aprovação do dono nas ações que a exigem. Se virar burocracia sem reduzir retrabalho, simplifique ou aposente com base na medição.
