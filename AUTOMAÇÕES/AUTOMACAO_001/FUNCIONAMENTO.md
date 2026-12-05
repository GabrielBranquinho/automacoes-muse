# Funcionamento — Automação 001

## Visão geral

A cada 6 horas, o agendamento `indeed-vagas-triagem-6h` verifica novos alertas do Indeed no Gmail e novas vagas no Indeed. Cada vaga nova é lida na descrição completa, pontuada de 0 a 100 e registrada. Somente vagas com nota 80 ou mais geram candidatura automática, com o currículo mais adequado. O responsável é avisado somente quando há algo que merece atenção.

## Critério de pontuação — 0 a 100

| Critério | Peso | O que conta |
|---|---|---|
| Função aderente | 0–30 | Manutenção industrial, eletromecânica, mecânica de manutenção, caldeiraria, soldagem, desenho industrial |
| Experiência compatível | 0–20 | Jovem aprendiz / técnico / júnior, ou experiência que já existe (Ternium, Oficina Central, caldeiraria e soldagem em treinamento) |
| Local | 0–15 | Rio de Janeiro, de Santa Cruz até no máximo o Centro; presencial distante desconta |
| Salário informado | 0–15 | Compatível com a realidade do responsável; sem salário informado fica "a verificar" |
| Formação pedida | 0–10 | Técnico em Mecânica / Química, curso de soldagem, AutoCAD |
| Sinal de risco | 0–10 (negativo) | Vaga genérica demais, sem empresa identificada, pedido de pagamento, ou exigência incompatível com o perfil |

## Classificação

- **80–100:** candidatar-se automaticamente, com o currículo adequado, sem limite diário (decisão de 5 de dezembro de 2026; antes, máximo 3 por dia).
- **70–79:** somente registrar, sem candidatar.
- **50–69:** somente registrar.
- **0–49:** registrar como descartada, com motivo.

A pontuação é uma triagem, não uma promessa de contratação. A descrição completa da vaga precisa ser lida antes de qualquer candidatura.

## Mapeamento de currículos

| Currículo | Uso |
|---|---|
| A — Técnico em Química | Laboratório e controle de qualidade |
| B — Mecânico | Mecânico e eletromecânico de manutenção |
| C — Soldador | Soldador E6013/E7018 e oxicorte |
| D — Caldeireiro | Caldeireiro e montagem |
| Completo | Somente para vaga ampla ou portal de CV único |

## Termos de busca

Mecânico de manutenção, eletromecânico, soldador, caldeireiro, técnico em química, desenhista industrial / AutoCAD, auxiliar de manutenção, auxiliar mecânico, ajudante de soldador, trainee manutenção, jovem aprendiz técnico, auxiliar de produção industrial.

Os termos de nível de entrada foram incluídos em 4 de dezembro de 2026 porque o responsável se declarou iniciante: vagas plenas que pedem 2 a 4 anos de experiência comprovada raramente chegam a 80 para o perfil dele.

## Fluxo — quem faz o quê

**Verificação (a cada 6 horas):**
1. Ler alertas do Indeed no Gmail e buscar vagas novas no Indeed.
2. Tirar duplicata por link exato ou por título + empresa + local. Vagas já avaliadas não são reavaliadas nem recandidatadas, salvo se o próprio anúncio mudar.

**Muse — julgamento:**
3. Ler a descrição completa da vaga, pontuar pelos critérios acima, escrever o motivo em uma frase e classificar.
4. Atualizar a planilha e criar ou atualizar o item no Notion.

**Candidatura (somente nota 80 ou mais):**
5. Entrar no Indeed com o login salvo e abrir a vaga exata.
6. Se o Indeed redirecionar para o site da empresa (por exemplo, Sólides), entrar com o login salvo daquele site.
7. Preencher somente com os dados do currículo e anexar o currículo adequado.
8. Confirmar o envio e registrar vaga, empresa, link, currículo usado, data, nota e status.
9. Se a candidatura exigir login, captcha, teste ou questionário obrigatório, o fluxo para e pede decisão: o questionário de perfil da Sólides (Profiler) só é respondido com autorização expressa, e somente com base no perfil documentado.

**Acompanhamento:**
10. Verificar no Gmail respostas de recrutadores e atualizar a etapa: triagem, entrevista, aprovado ou reprovado, com data e hora quando informadas.
11. Avisar o responsável somente quando há candidatura feita, mudança de etapa, aprovação ou convite para entrevista. Sem novidade relevante, não há relatório de rotina.

## Falha

- Se o RSS ou o Gmail falhar, o erro é registrado e nenhuma vaga é inventada.
- Se a descrição não abrir, a vaga fica como "a verificar — link não lido" e não é enviada como se estivesse confirmada.
- Se a candidatura exigir login, captcha, teste ou e-mail sem endereço visível, é registrada como bloqueada e avisada, sem fingir candidatura.
- Uma vaga parecida de outro site não vale como verificação da vaga exata do alerta do Indeed. Somente a vaga exata, a partir do seu próprio link e da sua descrição completa, é pontuada.
- Erros vão para a base de Incidentes do Notion e para o registro operacional.
