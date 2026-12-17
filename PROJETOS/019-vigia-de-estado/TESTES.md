# Testes — Vigia de estado

Antes de habilitar, nesta ordem:

1. **Dry-run, primeira passagem:** registra a linha de base, não acorda ninguém e não inicia o cooldown.
2. **Sem mudança:** passagem seguinte fica em silêncio.
3. **Mudança fora do cooldown:** desperta uma vez, atualiza a base e registra o horário.
4. **Mudança dentro do cooldown:** não desperta, marca pendente; na janela seguinte, desperta.
5. **Despertar vazio:** agente acorda, não acha item pendente e encerra em silêncio.
6. **Reivindicação:** dois despertares próximos não executam o mesmo item duas vezes (marcar + reler).
7. **Teste real:** gesto de verdade da pessoa na superfície; medir o tempo até a execução começar e registrar o número observado.

Só o teste 7 prova o caminho inteiro. Simulação aprovada não é produção aprovada — declare cada um como o que é.
