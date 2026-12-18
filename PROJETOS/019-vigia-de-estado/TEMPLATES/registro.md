# Registro de despertar do vigia

- Superfície vigiada (painel, checklist, formulário, status):
- Pasta de estado observada:
- Assinatura: hash sha256 do conteúdo (só o hash é guardado; o conteúdo não sai do script nem é registrado)
- Debounce de estabilidade: mudança confirmada só com o hash igual em duas passagens seguidas
- Intervalo de conferência (polling) e cooldown entre despertares:
- Evento do sistema (inotify/FSEvents): usado ou não, e por quê — inotify literal exige serviço residente; onde quem acorda o agente confere em intervalo, hash + debounce é a solução dentro da arquitetura
- Despertar em (data/hora):
- O que mudou (lido pelo agente pela via oficial, não pelo script):
- Item reivindicado e marca anti-duplicação:
- Resultado: executado | sem item pendente (silêncio) | aguardando decisão do dono
- Evidência de conclusão (leitura de volta, execução, link):
