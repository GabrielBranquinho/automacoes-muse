# Metodologia de medição — Vigia de estado

Medir com dado observado, nunca com impressão:

- **Latência:** horário do gesto da pessoa → horário em que a execução começou (progressão saiu do zero). Registrar por ocorrência; resumir em mediana e pior caso.
- **Despertares:** total por dia, separados em úteis (havia item) e vazios (só a progressão do agente mudou o estado). Despertar vazio frequente pede cooldown maior ou assinatura mais estreita.
- **Custo:** token gasto nos despertares no período, comparado ao custo da coleta agendada que o vigia substitui ou complementa.
- **Falhas:** gesto que não acordou ninguém (mudança sem metadado observável) conta como falha e vira ajuste de assinatura ou de rede de segurança — nunca some do relatório.

Ajuste de intervalo (15s/30s/60s) e de cooldown se decide com esses números: espera menor contra despertares vazios, não por preferência abstrata.
