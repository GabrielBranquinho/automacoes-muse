# Automações Muse

Repositório técnico permanente do projeto **Automações Muse**: automações, softwares, apps e sites, com documentação técnica, testes e registros.

## Objetivos

- Registrar todas as automações desenvolvidas.
- Documentar cada automação de forma completa e reproduzível.
- Manter um catálogo centralizado e um painel de acompanhamento.
- Preservar a biblioteca de prompts, o histórico de versões e os registros de testes e resultados.
- Servir como portfólio, biblioteca de automações e base de conhecimento compartilhável.

## Público-alvo

Pessoas interessadas em automação, desenvolvimento de software e documentação técnica, e quem quiser reproduzir as automações documentadas aqui.

## Estrutura

- `AUTOMAÇÕES/` — documentação individual de cada automação.
- `PROJETOS/` — softwares, apps e sites, com diário e decisões.
- `CONECTORES/` — documentação de cada conector (`CONECTORES/NOME.md`).
- `MODELOS/` — modelos de automação, prompt e testes.
- `GUIAS/` — como implementar, utilizar e resolver problemas.
- `PADRÕES/` — documentação, versionamento e identidade visual.
- `CATÁLOGO.md` — catálogo central das automações.
- `DASHBOARD.md` — painel de acompanhamento.
- `CHANGELOG.md` — histórico de alterações.
- `ÍNDICE.md` — índice de navegação.

## Automações

Quantidade de automações: 2.
Categorias: Automação agêntica: 1; Monitoramento: 1.
Última atualização: 2026-12-10.
Versão do repositório: 0.4.0 — **não lançada / em desenvolvimento**, sem tag nem release (decisão de 10/12/2026 de não criar release nesta fase).

## Regras de autorização

Em 5 de dezembro de 2026 o responsável concedeu autonomia total para atualizar o repositório e qualquer outro arquivo, revogando a regra anterior de pedir autorização com a pergunta exata a cada alteração. Exceção: arquivos pessoais do Drive na pasta "Minha Vida" (MINHA VIDA) — não alterar, mover ou excluir sem autorização explícita. Mantidas as regras de nunca registrar senhas, tokens ou chaves e de não declarar executado, testado ou compatível o que não foi verificado. "PARAR TUDO" suspende execuções e agendamentos. Falha crítica ou incidente de segurança continua com aviso imediato.

## Código e execução

Cada automação tem código real e executável na sua pasta (por exemplo, `AUTOMAÇÕES/AUTOMACAO_001/scripts/`), arquivo de configuração (`config.yaml`) e, quando aplicável, workflow de validação em `.github/workflows/` (o da 001 existe no repositório desde 05/12). Nenhuma integração com API é afirmada sem existir: a Automação 001 usa agendamento, Gmail, Indeed, Planilhas e Notion, sem API própria do Indeed. A Automação 002 usa pesquisa na web e atualização de página Space, sem API própria de portais de imóveis; sua validação é local, com `AUTOMAÇÕES/AUTOMACAO_002/scripts/validar_imoveis.py`.

## Verificar em 5 minutos

A partir da raiz do repositório, com Python 3.12 (somente biblioteca padrão, sem instalar dependências):

```bash
python3 "AUTOMAÇÕES/AUTOMACAO_001/scripts/pontuacao.py" --check
python3 "AUTOMAÇÕES/AUTOMACAO_001/scripts/gerar_dashboard.py" --check
python3 "AUTOMAÇÕES/AUTOMACAO_001/scripts/gerar_graficos.py" --check
python3 "AUTOMAÇÕES/AUTOMACAO_002/scripts/validar_imoveis.py" --check
python3 -m unittest discover -s "AUTOMAÇÕES/AUTOMACAO_001/scripts" -p "test_*.py" -v
```

Cada comando deve terminar com exit code 0. Os modos `--check` não escrevem arquivos.

**Limite importante:** a coleta de vagas e a candidatura da Automação 001 são **agênticas e externas a este repositório** (agendamento, Gmail, Indeed e navegador, conduzidos pelo agente). Não há coleta automatizada, scraping nem API do Indeed neste repositório: os scripts apenas processam e verificam dados já registrados no ledger `AUTOMAÇÕES/AUTOMACAO_001/dados/vagas-avaliadas.md`.

## Licença

MIT. Ver `LICENSE`.
