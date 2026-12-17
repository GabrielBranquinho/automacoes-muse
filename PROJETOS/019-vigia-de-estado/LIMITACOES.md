# Limitações — Vigia de estado

- Detecta mudança de estado, não o clique em si. Gravação que não altera metadados observáveis pode passar despercebida; redes de segurança (conferência a cada turno, coleta periódica) continuam necessárias.
- Despertares vazios existem: a progressão do próprio agente muda o estado. Cooldown + silêncio sem item pendente limitam o custo, não o zeram.
- Reivindicação anti-duplicação não é atômica; janela de duplicidade é mínima com cooldown e releitura, não inexistente.
- Latência nunca é zero: intervalo de observação no caso normal, até o cooldown se o gesto cair na janela.
- Estado só remoto, sem arquivo local, exige adaptação (observar endpoint leve ou outro sinal) — o script modelo cobre estado em arquivos locais.
- O vigia não amplia autonomia: só encurta o caminho entre gesto autorizado e execução. Exceções permanentes (gastar, comercial/sensível) seguem decisão da pessoa.
- Custo zero parado vale para o script local; o despertar gasta o token do agente que acorda, limitado pelo cooldown.
