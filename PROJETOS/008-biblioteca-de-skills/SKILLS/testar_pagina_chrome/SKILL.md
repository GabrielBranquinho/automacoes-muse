---
name: testar-pagina-chrome
description: Inspecionar e testar páginas web tecnicamente com Chrome DevTools MCP em modo isolado e headless, para console, rede e desempenho, sem perfil pessoal.
---

# Testar Página no Chrome

Arquivo autossuficiente: baixe este `.md`, coloque na sua IA e peça para executar. A IA deve fazer as perguntas de adaptação antes de começar e nunca presumir o ambiente do autor original.

## Quando usar

- Análise técnica de um site ou página: erros de console, requisições de rede, desempenho e estrutura renderizada.

## Quando não usar

- Para navegar e agir em sites como usuário (login, formulário, compra): para isso prefira o navegador principal do seu ambiente de IA.
- Com perfil pessoal do navegador: inspeção técnica roda isolada.

## Perguntas de adaptação

1. Qual página testar e o que exatamente verificar (console, rede, desempenho, um erro específico)?
2. O Chrome DevTools MCP já está instalado no seu ambiente? Qual versão?
3. A página exige login? Se exigir, a inspeção isolada não terá a sessão; defina com o dono como proceder sem expor credencial.

## Método

1. Avise o dono que vai usar o Chrome DevTools MCP antes de começar, só para ele saber.
2. Rode sempre isolado e headless, sem perfil pessoal e sem coleta de estatísticas de uso ou de desempenho externo (flags equivalentes a `--isolated --headless --no-usage-statistics --no-performance-crux`).
3. Capture evidência do que foi medido: mensagens de console, requisições relevantes e métricas, com a URL e o momento do teste.
4. Separe fato medido de interpretação; página que não carregou ou exigiu login é reportada como não verificada, não como aprovada.

## Portões de aprovação

- Testar página que exige credencial ou dado pessoal: só com decisão do dono e sem registrar segredo.

## Limites honestos

Esta skill não instala o Chrome DevTools MCP. Inspeção headless não reproduz tudo que um usuário real vê (extensões, sessão, dispositivo); declare o que ficou fora do teste.
