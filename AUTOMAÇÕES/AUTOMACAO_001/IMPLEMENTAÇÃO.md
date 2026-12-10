# Implementação — Automação 001

## Conectores usados

- Gmail via Zapier (conectado) — alertas do Indeed e respostas de recrutadores.
- RSS via Zapier (habilitado).
- Google Sheets via Zapier (conectado) — planilha `Muse_Registro_Operacional`, aba `VAGAS` e aba `EXECUÇÕES`.
- Notion via Zapier e via conector direto (conectado) — página "Automações Muse: Central", 7 bases.
- Telegram via Zapier (conectado, bot @Zapiertelegrambot) — ativo desde 5 de dezembro de 2026 (decisão do responsável): espelha os avisos do chat — nova vaga 80+ com candidatura feita, mudança de etapa, aprovação ou convite para entrevista. O chat de destino está registrado na configuração local da triagem, não neste repositório.
- Zapier Tables / Storage by Zapier (habilitados) — dedup e estado.
- AI by Zapier (habilitado) — apoio em classificação simples; o julgamento final é do Muse.
- GitHub — este repositório, documentação da automação.
- Google Drive — planilha de registro e pasta "Automações Muse".
- Navegador — candidatura no Indeed e no site da empresa.

## Passo a passo

1. **Ficha de desenho (2026-12-04).** A ficha foi preparada como rascunho, com pontuação de 0 a 100 e corte proposto de 70 para envio ao Telegram. O escopo final foi fechado depois, com as decisões do responsável.
2. **Escopo fechado (2026-12-04).** Somente Indeed; Santa Cruz, RJ, até no máximo o Centro do Rio; piso de R$ 1.621,00 (salário mínimo nacional de 2026, Decreto 12.797/2025); auto-candidatura somente nota 80 ou mais, no máximo 3 por dia (limite removido em 5 de dezembro de 2026 — sem limite diário desde então); currículos A a D e Completo com o mapeamento em `FUNCIONAMENTO.md`.
3. **Currículos.** Os 5 currículos do responsável foram lidos e mapeados por objetivo. A divergência de data de início da Ternium entre eles é ignorada por instrução do responsável.
4. **Monitoramento (2026-12-04).** Criado o agendamento `indeed-vagas-triagem-6h`, a cada 6 horas, com o prompt executor em `PROMPT.md`. Termos de nível de entrada incluídos no mesmo dia.
5. **Registro.** Criadas a aba `VAGAS` na planilha `Muse_Registro_Operacional` e a tarefa correspondente no Notion. O ledger de dedup fica em `workspace/goals/candidaturas-a-vagas-industriais-no-indeed/hidden_files/vagas-avaliadas.md` (não publicado neste repositório).
6. **Logins no cofre.** Login do Indeed e login da Sólides salvos no cofre e usados automaticamente. Senhas nunca são registradas em arquivos ou memória.
7. **Candidatura pelo navegador (2026-12-05).** Primeira candidatura enviada para a SILIMED com o currículo A. O fluxo exigiu login direto na Sólides e o preenchimento do questionário de perfil (Profiler) como etapa obrigatória, respondido somente após autorização expressa do responsável e somente com base no perfil documentado.
8. **Validação (até 2026-12-12).** Validação de 1 semana somente no Indeed. Revisão agendada para 12 de dezembro de 2026, às 9h (`indeed-validacao-revisao-1-semana`), com evento na agenda. Somente depois da revisão será decidida a expansão para LinkedIn, Catho, InfoJobs e outros.
9. **Atualização diária.** Por instrução de 5 de dezembro de 2026, a atualização no GitHub, no Notion e no Drive é feita todo dia para esta automação. A cada nova automação implementada, a frequência de atualização nesses meios deve ser perguntada ao responsável.
10. **Documentação neste repositório (2026-12-05).** Esta pasta, mais a linha no `CATÁLOGO.md`, o painel em `DASHBOARD.md` e a versão 0.2.0 no `CHANGELOG.md`.
11. **Telegram (2026-12-05).** Espelhamento dos avisos ativado por decisão do responsável: vaga 80+ com candidatura feita, mudança de etapa, aprovação ou convite para entrevista chegam no Telegram via Zapier, além do chat. Passo adicionado ao agendamento `indeed-vagas-triagem-6h`. Testado com mensagem de teste em 5 de dezembro de 2026 às 23h22 (message_id 4, entrega confirmada pelo Zapier). O chat de destino fica na configuração local da triagem, fora do repositório.

## Arquivos desta pasta

- `README.md` — ficha completa da automação, seguindo o modelo em `MODELOS/MODELO_AUTOMAÇÃO.md`.
- `FUNCIONAMENTO.md` — critério de pontuação, classificação, mapeamento de currículos e fluxo.
- `IMPLEMENTAÇÃO.md` — este arquivo.
- `PROMPT.md` — prompt original e prompt reproduzível.
- `TESTES.md` — testes realizados e resultados.
- `LIMITAÇÕES.md` — limitações e solução de problemas.
- `IMAGENS/` — gráficos SVG gerados por `scripts/gerar_graficos.py`, com `README.md` descrevendo cada imagem.
- `config.yaml` — fonte (só Indeed), região, piso, corte, currículos, termos de busca e agendamento.
- `requirements.txt` — sem dependências externas; somente biblioteca padrão do Python 3.12.
- `dados/vagas-avaliadas.md` — cópia do ledger de dedup (verificada quanto a dados bloqueados antes da cópia).
- `scripts/pontuacao.py` — pontuação, classificação, dedup e verificação do ledger (`--check`).
- `scripts/gerar_dashboard.py` — regenera `DASHBOARD.md` a partir do ledger (`--check` só verifica).
- `scripts/gerar_graficos.py` — gera os 3 SVGs em `IMAGENS/` a partir do ledger.
- `scripts/test_pontuacao.py` — testes unittest das funções puras e do parser de `pontuacao.py` (ledger sintético; não lê o ledger real).

## Código e execução local

Código real em Python 3.12, somente biblioteca padrão (sem dependências
externas — ver `requirements.txt`). Todos os comandos abaixo rodam a
partir de `AUTOMAÇÕES/AUTOMACAO_001/`:

```bash
python3 scripts/pontuacao.py --check    # verifica o ledger, sem escrever nada
python3 scripts/gerar_dashboard.py --check  # verifica o dashboard, sem escrever nada
python3 scripts/gerar_dashboard.py      # regenera DASHBOARD.md a partir do ledger
python3 scripts/gerar_graficos.py       # gera os 3 SVGs em IMAGENS/
```

- `pontuacao.py` lê `dados/vagas-avaliadas.md`, conta as linhas das seções "Checagem" (o pré-monitoramento conta separadamente) e confere os totais contra os valores vigentes de `ESPERADO` no próprio script — os números em tempo presente são os da saída de `--check` e do `DASHBOARD.md` gerado, com data de corte (corte de 2026-12-09, 20h04: 122 avaliadas em 21 checagens, 3 de pré-monitoramento, 2 notas 80+, 9 entre 70–79, 111 descartadas, 2 enviadas, 1 resposta). Verifica que a soma dos 6 componentes de cada vaga bate com a nota registrada, classifica (80+ candidatar, 70–79 registrar, abaixo de 70 descartada) e faz o dedup por jk, com fallback título + empresa + local. Detecta o par duplicado El Misti / V&D (conteúdo idêntico, jk diferente) e avisa que as 5 linhas sem jk no texto do ledger tornam a unicidade NÃO VERIFICÁVEL (D3) — 2 dessas linhas tiveram o jk recuperado depois (2026-12-07 08h32: Atento Brasil e Ajudante Geral Cordovil), de modo que o efetivo documentado sem jk é 3.
- `gerar_dashboard.py` recalcula os números a partir do ledger e regenera `DASHBOARD.md` a partir de um template embutido que preserva as seções e o texto do dashboard atual, substituindo apenas os valores calculados. Os tempos medidos (seção 8) são constantes verificadas, não recalculadas. Se qualquer número divergir dos valores esperados vigentes (`ESPERADO` em `pontuacao.py`), o script para e reporta a divergência em vez de publicar número errado.
- `gerar_graficos.py` gera `IMAGENS/distribuicao-notas.svg`, `IMAGENS/funil.svg` e `IMAGENS/linha-temporal.svg` como SVG puro, com valores só do ledger.

Saídas reais da execução de 2026-12-05: ver "Teste automatizado — 2026-12-05" em `TESTES.md`.

## Workflow de validação

`.github/workflows/validate.yml` (na raiz do repositório) roda em push e
pull request que toquem `AUTOMAÇÕES/AUTOMACAO_001/**`,
`AUTOMAÇÕES/AUTOMACAO_002/**` ou o próprio workflow, no Python 3.12.
Histórico: criado em 2026-12-05 (commit `c1cbbf4`, via GitHub web, após
a integração do GitHub ter recusado a criação por erro 403), já com a
etapa de verificação de existência dos arquivos obrigatórios da 001 —
a descrição anterior de "versão simplificada, sem essa etapa" estava
incorreta. A ampliação para a 002 foi preparada em 10/12/2026, recusada
na primeira tentativa com erro 403 da integração (sem permissão para
workflows) e **aplicada em 10/12/2026** (commit `b7b00fd`, "ci: ampliar
validação para 001 e 002"). A tag `v0.3.0` foi publicada antes do commit
do workflow original e não o inclui.

Etapas do workflow vigente (conferidas no arquivo em 10/12/2026):

1. Verifica que os arquivos obrigatórios da 001 existem (os 6 `.md`, `config.yaml`, `requirements.txt`, `dados/vagas-avaliadas.md`, os 3 scripts e os 3 SVGs) e os da 002 (`README.md`, `TESTES.md`, `DASHBOARD.md`, `config.yaml`, `requirements.txt`, `dados/imoveis.md`, `scripts/validar_imoveis.py`).
2. Roda `python3 scripts/pontuacao.py --check`, `python3 scripts/gerar_dashboard.py --check` e `python3 scripts/gerar_graficos.py --check` a partir de `AUTOMAÇÕES/AUTOMACAO_001/`.
3. Roda os testes unittest da 001 (`python3 -m unittest discover -s "AUTOMAÇÕES/AUTOMACAO_001/scripts" -p "test_*.py" -v`).
4. Roda `python3 scripts/validar_imoveis.py --check` a partir de `AUTOMAÇÕES/AUTOMACAO_002/`.

A execução no GitHub Actions não foi afirmada sem evidência verificável
pelas ferramentas disponíveis nesta rodada.

O workflow valida apenas os arquivos do repositório. Não há integração
com API do Indeed, do Gmail ou de qualquer outro serviço nele.
