# 004 — Central de Monitoramento

Painel único que mostra agentes, automações, conexões, tarefas e agendamentos do sistema, atualizado sempre no menor intervalo entre as automações monitoradas.

- Categoria: Painel / observabilidade
- Dificuldade: Média
- Status: Implementada (painel atualizado no menor intervalo das automações)
- Atualizado em: 2026-12-15

## Evidência e estado real
Painel real em uso, com refresh agendado a cada 6h (menor intervalo atual, o da triagem de vagas), auditores por destino em modo sombra e análise contínua diária com auditoria independente. Divergências encontradas são registradas, não escondidas.

## Como reproduzir
Baixe [`SKILL.md`](SKILL.md) e coloque na sua IA. Ela fará a entrevista de adaptação e executará adaptado à sua realidade. [`WORKFLOW.md`](WORKFLOW.md) descreve o fluxo completo, [`PROMPT.md`](PROMPT.md) traz o prompt reproduzível e [`CONFIG.example.yaml`](CONFIG.example.yaml) as variáveis.

## Legado
Sem pasta legada neste repositório; nasce direto em `PROJETOS/`.

## Limites
O painel mostra o estado registrado nas fontes; não prova que uma automação externa executou se a fonte não registrou.
