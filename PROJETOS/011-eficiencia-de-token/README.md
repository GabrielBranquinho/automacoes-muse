# 011 — Eficiência de token e validação

Estudo de caso reproduzível: como gastar menos token com um agente sem perder qualidade.

## Problema
Pergunta simples respondida com parede de texto gasta token, tempo de leitura e atenção. Skill longa lida em tarefa pequena gasta mais do que economiza.

## Solução em duas camadas
1. **Regra permanente enxuta** (vale sempre, sem precisar repetir): responder enxuto por padrão; profundidade só quando a tarefa exige ou é pedida.
2. **Skill curta só para tarefa média/grande** (`SKILL.md` neste projeto): múltiplas frentes, delegação, código, automação, documento longo. Nunca em pergunta simples.

## Hipótese
Regra permanente + skill condicional economiza mais que skill sempre lida, sem aumentar retrabalho.

## Como reproduzir
1. Grave a regra enxuta nas instruções permanentes do seu agente.
2. Copie `SKILL.md` para a pasta de skills do seu agente.
3. Meça antes/depois com `MEDICAO.md`: tamanho médio de resposta e retrabalho (correções pedidas). Token exato nem sempre é visível ao usuário — não invente esse número.
4. Código só entra se provar resultado: rodar, mostrar saída/exit code, comparar antes/depois. Sem prova, descarta.

## Limites
Economia nunca vence qualidade, segurança ou correção. Se enxutar prejudicar, declare o trade-off em uma linha e aprofunde.
