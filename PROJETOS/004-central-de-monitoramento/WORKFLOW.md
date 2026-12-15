# Workflow — Central de Monitoramento

## Fluxo
1. Inventarie automações, agendamentos, conexões e tarefas com dono, frequência e última execução.
2. Defina a regra de refresh: o painel atualiza no menor intervalo entre as automações. Ao criar, pausar ou remover automação, recalcule o mínimo.
3. Mostre por item: estado, última execução, próximo disparo, resultado e divergências abertas.
4. Separe fato verificado de estado presumido: item sem evidência recente aparece como 'não verificado', nunca como 'ok'.
5. Rode auditores por destino (repositório, notas, arquivos) comparando o que cada fonte diz e registrando divergência sem corrigir por conta própria no modo sombra.
6. Mantenha análise contínua e auditoria em papéis separados: quem analisa não é quem audita a análise.

## Portões
- Painel público não mostra dado pessoal, credencial, documento ou valor privado.
- Refresh não executa a automação monitorada; só lê e exibe estado.

## Avisos
Frequência e canal são definidos na entrevista de adaptação (ver `SKILL.md`). Falha crítica ou incidente de segurança: aviso imediato. Rotina sem novidade: resumo curto no ciclo combinado, sem silêncio que pareça execução.
