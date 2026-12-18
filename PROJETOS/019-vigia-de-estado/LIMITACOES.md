# Limitações — Vigia de estado

- Detecta mudança de estado, não o clique em si. Com assinatura por hash sha256, qualquer byte alterado é detectado — inclusive mesmo tamanho e mesmo segundo, furo da versão por metadados apontado por plugandship no TabNews (17/12/2026). Gesto que não grava no estado observado ainda pode passar; redes de segurança continuam necessárias.
- Inotify/FSEvents literal não entra onde quem acorda o agente é um hook/agendador em intervalo: exige serviço residente para escutar o evento e não encurta o caminho sozinho. Hash + debounce de estabilidade é a solução dentro dessa arquitetura; com serviço residente disponível, evento do sistema é preferível.
- Despertares vazios existem: a progressão do próprio agente muda o estado. Cooldown + silêncio sem item pendente limitam o custo, não o zeram.
- Reivindicação anti-duplicação não é atômica; janela de duplicidade é mínima com cooldown e releitura, não inexistente.
- Latência nunca é zero: intervalo de observação no caso normal, até o cooldown se o gesto cair na janela.
- Estado só remoto, sem arquivo local, exige adaptação (observar endpoint leve ou outro sinal) — o script modelo cobre estado em arquivos locais.
- O vigia não amplia autonomia: só encurta o caminho entre gesto autorizado e execução. Exceções permanentes (gastar, comercial/sensível) seguem decisão da pessoa.
- Custo zero parado vale para o script local; o despertar gasta o token do agente que acorda, limitado pelo cooldown.
