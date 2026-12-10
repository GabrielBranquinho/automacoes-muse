# Automação 001 — Triagem agêntica de vagas industriais

- ID: AUTOMACAO_001
- Nome: Triagem agêntica de vagas industriais
- Descrição: Triagem agêntica de vagas industriais no Indeed, com pontuação de 0 a 100 por aderência ao perfil e auto-candidatura para nota 80 ou mais, com acompanhamento da etapa do processo seletivo.
- Problema resolvido: volume de alertas de vagas, pouco tempo para filtrar e risco de perder uma vaga aderente. O contrato de jovem aprendiz na Ternium Brasil estava previsto para terminar em dezembro de 2026, sem confirmação de efetivação (registro de 13 de outubro de 2026).
- Objetivo: avaliar continuamente vagas industriais no Indeed, registrar todas as avaliadas com motivo, candidatar-se automaticamente apenas às de alta aderência e avisar sobre mudança de etapa, aprovação ou convite para entrevista.
- Funcionamento: ver `FUNCIONAMENTO.md`.
- Fluxo de execução: ver `FUNCIONAMENTO.md`.
- Gatilhos: alerta do Indeed por e-mail (Gmail) e busca no Indeed, verificados a cada 6 horas pelo agendamento `indeed-vagas-triagem-6h`.
- Condições:
  - Fonte: somente Indeed, por enquanto. LinkedIn, Catho, InfoJobs e outros não estão incluídos. Decisão de 5 de dezembro de 2026: validar só o Indeed por 1 semana primeiro, até 12 de dezembro de 2026, antes de expandir.
  - Região: de Santa Cruz, Rio de Janeiro, até no máximo o Centro do Rio.
  - Salário: piso de R$ 1.621,00, salário mínimo nacional de 2026 (Decreto 12.797/2025). Salário informado abaixo do piso descarta a vaga. Salário não informado fica como "a verificar" e não descarta sozinho.
  - Auto-candidatura: somente nota 80 ou mais, sem limite diário (limite de 3 por dia removido em 5 de dezembro de 2026).
  - Nota 70 a 79: somente registrar, sem candidatar.
  - Abaixo de 70: registrar como descartada, com motivo.
- Ações executadas:
  1. Ler alertas do Indeed no Gmail e buscar vagas novas no Indeed.
  2. Tirar duplicata por link exato ou por título + empresa + local.
  3. Ler a descrição completa da vaga e pontuar de 0 a 100.
  4. Registrar a vaga na planilha e no Notion.
  5. Para nota 80 ou mais, candidatar-se com o currículo adequado e registrar a candidatura.
  6. Verificar respostas de recrutadores no Gmail e atualizar a etapa do processo.
  7. Avisar no chat e espelhar no Telegram somente o que mudou e merece atenção: candidatura feita, mudança de etapa, aprovação ou convite para entrevista.
- Variáveis:
  - `CORTE_AUTO_CANDIDATURA`: 80
  - `LIMITE_CANDIDATURAS_DIA`: sem limite (removido em 5 de dezembro de 2026; antes, 3 por dia)
  - `PISO_SALARIAL`: R$ 1.621,00
  - `REGIAO`: Santa Cruz, RJ, até o Centro do Rio
  - `INTERVALO_VERIFICACAO`: 6 horas
  - `FONTE`: Indeed (somente)
- Dependências:
  - Gmail via Zapier (conectado) — alertas do Indeed.
  - RSS via Zapier (habilitado).
  - Google Sheets via Zapier (conectado) — planilha `Muse_Registro_Operacional`, aba `VAGAS`.
  - Notion via Zapier e via conector direto (conectado) — página "Automações Muse: Central", 7 bases.
  - Telegram via Zapier (conectado, bot @Zapiertelegrambot) — ativo desde 5 de dezembro de 2026: espelha os avisos do chat (vaga 80+ com candidatura feita, mudança de etapa, aprovação ou convite para entrevista).
  - Zapier Tables / Storage by Zapier (habilitados) — dedup e estado.
  - AI by Zapier (habilitado) — apoio em classificação simples; o julgamento final é do Muse.
  - Login do Indeed e da Sólides no cofre.
  - Navegador para a candidatura (a candidatura é feita no site da empresa, por exemplo Sólides, quando o Indeed redireciona).
- Permissões:
  - Leitura do Gmail (alertas do Indeed e respostas de recrutadores).
  - Escrita na planilha `Muse_Registro_Operacional` e no Notion.
  - Uso do login salvo do Indeed e da Sólides, sempre pelo cofre.
  - Candidatura automática somente para nota 80 ou mais, conforme autorização de 4 de dezembro de 2026.
- Requisitos Android: não aplicável. A automação roda em Zapier e Muse, não no Android.
- Compatibilidade: Zapier, Gmail, Google Sheets, Notion, Indeed, Sólides. Sem Google Agenda / Calendar, por pedido do responsável.
- Implementação passo a passo: ver `IMPLEMENTAÇÃO.md`.
- Instruções de utilização:
  - Não é preciso acionar manualmente: a verificação roda a cada 6 horas.
  - Para parar, dizer "PARAR TUDO" ou pedir para parar; o monitoramento também para quando houver confirmação de contratação.
  - O responsável é avisado no chat e no Telegram somente quando há candidatura feita, mudança de etapa, aprovação ou convite para entrevista.
  - A revisão de 1 semana está marcada para 12 de dezembro de 2026, às 9h, com evento na agenda.
- Prompt original: ver `PROMPT.md`.
- Prompt reproduzível: ver `PROMPT.md`.
- Testes realizados: ver `TESTES.md`.
- Resultados: ver `TESTES.md`.
- Limitações: ver `LIMITAÇÕES.md`.
- Solução de problemas: ver `LIMITAÇÕES.md`.
- Segurança e privacidade:
  - Nenhum telefone, e-mail, CPF ou senha é registrado nos arquivos do repositório.
  - Senhas e logins ficam somente no cofre, e são usados automaticamente quando salvos, conforme instrução de 5 de dezembro de 2026.
  - A automação nunca inventa requisitos, salário, link, e-mail de destino ou data de entrevista. Se a descrição completa não abrir, a vaga fica como "a verificar — link não lido".
  - A vivência na Ternium é descrita como observação em caldeiraria e soldagem, não como execução profissional.
  - A divergência de data de início da Ternium entre os currículos (o currículo Completo diz 06/2025 a 12/2026; os outros quatro dizem 07/2026 a 12/2026) é ignorada por instrução do responsável em 4 de dezembro de 2026.
- Histórico de alterações:
  - 2026-12-04: ficha de desenho criada; escopo fechado (só Indeed, Santa Cruz ao Centro, piso R$ 1.621,00, auto-candidatura só nota 80+).
  - 2026-12-04: monitoramento criado (a cada 6 horas, agendamento `indeed-vagas-triagem-6h`); termos de nível de entrada incluídos.
  - 2026-12-05: primeira candidatura enviada (SILIMED, nota 83, currículo A, etapa 1/3 na Sólides).
  - 2026-12-05: decisão de validar só o Indeed por 1 semana, até 12 de dezembro de 2026; atualização diária no GitHub, no Notion e no Drive; autonomia total concedida para atualização de repositório e arquivos.
  - 2026-12-05: limite de 3 candidaturas por dia removido — nota 80+ inscreve, sem limite diário, até a contratação.
  - 2026-12-05: código executável em `scripts/` (pontuação, dedup, geração do `DASHBOARD.md` e gráficos), `config.yaml` e workflow de validação em `.github/workflows/validate.yml` (ativo desde 2026-12-05, commit c1cbbf4, já com a etapa de verificação de existência dos arquivos obrigatórios da 001 — a descrição anterior de "versão simplificada" estava incorreta e foi corrigida em 10/12/2026).
  - 2026-12-10: workflow ampliado para validar também a Automação 002, `gerar_graficos.py --check` e os testes unittest da 001 (commit b7b00fd); números em tempo presente de `GUIAS/COMO_REPRODUZIR_TRIAGEM.md` e `IMPLEMENTAÇÃO.md` alinhados ao corte de 2026-12-09, 20h04, remetendo ao ledger/dashboard gerado.
- Status: Implementada
- Versão: 1.0.0
