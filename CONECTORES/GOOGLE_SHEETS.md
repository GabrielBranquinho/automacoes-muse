# Conector: Google Sheets

- Identidade e missão: registro operacional da Automação 001.
- Capacidades verificadas: leitura e escrita na planilha `Muse_Registro_Operacional` (id `1iqhklGXUkbtbw9GmOoDSRKzFn6bvLxPifXrax8X7mF8`), abas VAGAS e EXECUÇÕES.
- Papel na fonte única da verdade: Planilhas = registros de execução, testes e métricas.
- Papel na Automação 001: aba VAGAS com as 26 avaliadas nas checagens; aba EXECUÇÕES com as 3 execuções. Correções de 2026-12-05 (v0.3.0): versão "rascunho" na aba EXECUÇÕES corrigida para 1.0.0 (D4) e 3 linhas pré-monitoramento registradas na aba VAGAS (D2), totalizando 29 linhas no ledger; colunas de jk, CV, motivo e decisão adicionadas (D3). Verificação por leitura de volta registrada em `AUTOMAÇÕES/AUTOMACAO_001/ANALISE/QUALIDADE_DOS_DADOS.md`.
- Dados e segurança: sem dados bloqueados (nome completo, telefone, CPF, data de nascimento, endereço completo, currículos PDF) na planilha.
- Testes: notas conferem com o ledger nas 3 checagens (ver `AUTOMAÇÕES/AUTOMACAO_001/ANALISE/QUALIDADE_DOS_DADOS.md`).
- Falhas: se o registro falhar, mantém-se o registro mínimo no ledger, sem inventar que foi registrado.
- Status: conectado (verificado em 2026-12-05).
