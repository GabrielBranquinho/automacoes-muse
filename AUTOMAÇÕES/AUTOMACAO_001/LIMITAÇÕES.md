# Limitações — Automação 001

## Limitações conhecidas

- **Somente Indeed.** LinkedIn, Catho, InfoJobs, Gupy e outros não estão incluídos. A expansão depende da revisão de 12 de dezembro de 2026.
- **Verificação por amostragem, não contínua.** O monitoramento roda a cada 6 horas. Vagas podem aparecer e fechar entre as verificações.
- **Cobertura incompleta em algumas buscas.** Na checagem de 2026-12-05 08:32, em 4 buscas (eletromecânico, desenhista, trainee, auxiliar de produção industrial) somente a primeira vaga foi lida; os demais resultados seguem pendentes. Não é possível afirmar que não existe vaga 80+ oculta nesses lotes.
- **Notas preliminares não são confirmação.** Flexpoli (74) e Cladtek (68) seguem sem leitura da descrição completa do anúncio exato. Somente a leitura completa valida a nota.
- **Candidatura depende do site da empresa.** Quando o Indeed redireciona para o site da empresa (por exemplo, Sólides), a candidatura exige login naquele site, e pode exigir questionário obrigatório (Profiler). Sem login válido ou sem autorização para o questionário, a candidatura fica bloqueada.
- **Login e captcha.** Portais podem exigir login, captcha ou verificação em duas etapas. O fluxo registra o bloqueio e avisa, sem fingir candidatura.
- **Mapeamento de níveis na Sólides.** A Sólides não oferece os níveis Profissionalizante e Aperfeiçoamento; eles foram marcados como Ensino Técnico no cadastro.
- **Sem WhatsApp.** A candidatura não é feita pelo WhatsApp. O WhatsApp somente vale quando a própria vaga pede envio por lá, ou quando o recrutador chama por lá depois da candidatura.
- **Sem Google Agenda.** A automação não usa agenda, por pedido do responsável. A data da revisão de 12 de dezembro de 2026 está na agenda como evento, mas a triagem em si não depende de agenda.
- **A pontuação não garante contratação.** A nota mede aderência ao perfil, não probabilidade de contratação.

## Solução de problemas

| Problema | O que fazer |
|---|---|
| Vaga 80+ sem candidatura | Verificar o log da execução: login bloqueado, captcha, questionário obrigatório ou e-mail de destino ausente. Registrar como bloqueada e avisar o responsável. |
| Login do Indeed ou da Sólides rejeitado | Atualizar a senha no cofre. Senhas nunca são registradas em arquivos ou memória. |
| Descrição da vaga não abre | Marcar a vaga como "a verificar — link não lido" e não candidatar como se estivesse confirmada. |
| Duplicata reaparece na busca | Confirmar o dedup por link exato ou título + empresa + local e não reavaliar. |
| Vaga parecida em outro site | Não usar como verificação da vaga exata do Indeed. Somente o anúncio exato, com seu próprio link e descrição completa, é pontuado. |
| Nenhuma vaga 80+ na semana | Verificar a cobertura das buscas antes de concluir que não há vagas. A revisão de 12 de dezembro de 2026 decide sobre a expansão para outros portais. |
| Erro de importação do currículo na Sólides | Completar ano e nível somente com os dados do currículo. Não inventar anos ou níveis e não excluir formação original sem autorização. |

## Status

Implementada, não Validada. Validação de 1 semana até 12 de dezembro de 2026.
