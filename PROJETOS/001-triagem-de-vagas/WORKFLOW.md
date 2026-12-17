# Workflow — Triagem agêntica de vagas

## Fluxo
1. Monte o perfil factual: formação, credenciais, experiências reais (separando o que executou do que só observou), cidade, disponibilidade e desqualificadores. Nada fora dessa ficha pode ser afirmado em formulário.
2. Defina os portões binários antes de buscar: função alinhada, requisitos obrigatórios atendidos de verdade, salário informado maior ou igual ao piso (não informado não bloqueia, se assim decidir), local aceitável, escala/horário aceitável. Requisito apenas desejável não bloqueia.
3. Escolha os portais e fixe uma ordem sequencial. Um portal por vez, nunca dois ao mesmo tempo; cada portal fecha seu registro com leitura de volta antes do próximo.
4. Em cada checagem, colete anúncios novos e também uma varredura de anúncios recentes ainda não analisados, se configurado.
5. Deduplique entre portais por identificador do anúncio e por título+empresa+local. Vaga repetida não entra duas vezes nas contagens.
6. Leia a descrição completa antes de pontuar ou decidir. Nota preliminar sem leitura completa induz a erro e é proibida neste método.
7. Confira requisito a requisito: atende / não atende / não informado. Descrição vazia ou empresa confidencial sem detalhe verificável fica segurada como 'a verificar', sem candidatura.
8. Aplique os portões. A nota de 0 a 100, se usada, é só prioridade interna de leitura: não bloqueia nem autoriza candidatura sozinha.
9. Antes de candidatar por portal que usa currículo cadastrado, verifique esse currículo e confirme com o dono se pode atualizar. Realinhe pretensão, título e resumo à vaga quando o portal exigir.
10. Preencha formulários só com dados factuais conhecidos. Campo sem resposta conhecida, pergunta subjetiva/comportamental, teste, pretensão não definida ou dado sensível vira pergunta exata ao dono; a candidatura só conclui após a resposta.
11. Registre no ledger: portal, empresa, função, local, salário informado, requisitos conferidos, decisão e motivo, currículo usado e etapa do processo.
12. Avise em cada checagem, separado por plataforma, com quebra por origem em todo total. Mudança de etapa, aprovação e entrevista são avisos imediatos, com data e hora quando informadas.
13. Consolide diariamente: totais reconciliados, candidaturas aguardando retorno, respostas e entrevistas. Divergência entre fontes é registrada, nunca maquiada.

## Portões
- Candidatura só com todos os portões aprovados após leitura completa e dedup.
- Vaga atrás de paywall, assinatura ou teste pago: registrar como bloqueada, sem gasto e sem fingir envio.
- Login expirado, 2FA, limite de taxa ou bloqueio: parar só aquele portal na rodada, sem retry em loop, e seguir os demais.
- Nunca inventar experiência, diploma, registro profissional ou disponibilidade em perfil ou formulário.

## Avisos
Frequência e canal são definidos na entrevista de adaptação (ver `SKILL.md`). Falha crítica ou incidente de segurança: aviso imediato. Rotina sem novidade: resumo curto no ciclo combinado, sem silêncio que pareça execução.


## Extensão: monitoramento de e-mail de recrutadores a cada 2 horas

Adicionada em 16/12/2026, dentro deste projeto (não é projeto separado): com dezenas de candidaturas aguardando, checar e-mail só na triagem de 6 horas atrasa prazo curto — etapa com janela de 24 horas pode vencer entre checagens.

- Cadência: a cada 2 horas, só respostas, convites, avanços, reprovações e prazos ligados às candidaturas registradas.
- Aviso só com novidade; sem novidade, silêncio (monitoramento que avisa sempre vira ruído e é ignorado).
- Deduplicação contra o registro: o mesmo evento visto no portal e no e-mail é um evento só.
- Etapa nova registrada com data/hora exata, empresa, vaga, nota da vaga e prazo.
- Nunca responder recrutador automaticamente e nunca iniciar teste: resposta segue aprovação do usuário; teste é do usuário.
- Análise geral da caixa de e-mail continua fora do escopo: o monitoramento é estreito, só candidaturas.

```mermaid
graph TD
 A[E-mail novo] --> B{Ligado a candidatura registrada?}
 B -- não --> C[Ignora]
 B -- sim --> D{Evento já registrado?}
 D -- sim --> C
 D -- não --> E[Registra etapa e prazo]
 E --> F[Avisa com destaque e prazo]
```

Caso que justificou: etapa liberada com prazo de 24 horas detectada no mesmo dia pelo monitoramento de 2 horas, com tempo de fazer o teste com calma em vez de descobrir na checagem seguinte.
