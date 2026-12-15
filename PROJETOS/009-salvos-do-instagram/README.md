# 009 — Organização dos salvos do Instagram

Classifica centenas de posts salvos em coleções temáticas agrupadas, sem remover nada dos salvos, e declara exatamente o que a API não alcança.

- Categoria: Organização / redes sociais
- Dificuldade: Média
- Status: Implementada parcialmente (maioria classificada via API; restante exige navegador logado)
- Atualizado em: 2026-12-15

## Evidência e estado real
Projeto real: 834 posts salvos, 25 coleções temáticas planejadas, 722 posts retornados pela API classificados e adicionados às coleções sem remover dos salvos; 112 restantes inacessíveis pela API, pendentes de coleta via navegador após login.

## Como reproduzir
Baixe [`SKILL.md`](SKILL.md) e coloque na sua IA. Ela fará a entrevista de adaptação e executará adaptado à sua realidade. [`WORKFLOW.md`](WORKFLOW.md) descreve o fluxo completo, [`PROMPT.md`](PROMPT.md) traz o prompt reproduzível e [`CONFIG.example.yaml`](CONFIG.example.yaml) as variáveis.

## Legado
Sem pasta legada neste repositório; nasce direto em `PROJETOS/`.

## Limites
A API pode não retornar todos os salvos; o restante depende de acesso logado e pode mudar se posts forem apagados pelos autores.
