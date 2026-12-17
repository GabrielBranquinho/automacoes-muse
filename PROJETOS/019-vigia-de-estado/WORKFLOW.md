# Workflow — Vigia de estado

1. **Mapear a superfície:** onde o estado mora, qual gesto da pessoa importa (autorizar, aprovar, responder, mudar status) e qual é a via oficial de leitura.
2. **Adaptar o script modelo:** placeholders de pasta de estado, pasta de controle, intervalo, cooldown e comando que acorda o agente.
3. **Dry-run:** primeira passagem registra linha de base sem despertar; sem mudança, silêncio.
4. **Simulação:** mudança fora do cooldown acorda; dentro do cooldown fica pendente e dispara na janela seguinte; despertar sem item pendente encerra em silêncio.
5. **Habilitar** no mecanismo local de hooks/agendamento, no intervalo escolhido (15s para espera curta; 60s para o mínimo de passagens).
6. **Teste real:** gesto de verdade da pessoa, tempo até a execução começar medido e registrado.
7. **Operação:** despertar → agente lê pela via oficial → reivindica (marca + relê) → executa com progressão → verifica por leitura de volta → encerra. Exceções permanentes (gastar, comercial/sensível) nunca executam pelo vigia.
8. **Superfície nova** com gesto da pessoa ganha vigia equivalente no mesmo ciclo em que é criada.
