# Metodologia — Automação 001
## Versão 1.0.0 — Fase 1, Diagnóstico, 2026-12-05
## Atualização: análise contínua de 2026-12-05, 21h01 (subagente de análise)

## Regra de honestidade operacional

Todo fato registrado usa um destes estados, sem misturar:

- PROPOSTO: ideia ou plano, ainda sem configuração.
- CONFIGURADO: agendamento, conector ou regra criada, ainda sem execução.
- EXECUTADO: a ação rodou, com registro de quando e o que fez.
- VERIFICADO: o resultado foi conferido na fonte (ledger, planilha, GitHub, retorno do recrutador).
- BLOQUEADO: travou por login, Profiler, cobertura, site fora ou decisão pendente, com motivo.
- NÃO VERIFICÁVEL: não há fonte para confirmar, e não se afirma como fato.

Separar sempre: fato, cálculo, estimativa, hipótese e recomendação. Indicar
confiança alta, moderada ou baixa quando a afirmação depender de poucos casos.

## Como a nota é calculada

- Seis critérios, total 0–100: função 0–30, experiência 0–20, local 0–15,
  salário 0–15, formação 0–10, risco negativo 0–10.
- Nota preliminar: só título, empresa e salário, sem leitura da descrição
  completa. Nunca vira decisão de candidatura e nunca vira resultado público.
- Nota final: só após leitura da descrição completa do anúncio exato do Indeed.
- Corte de auto-candidatura: nota final 80 ou mais, máximo 3 candidaturas por dia.
- 70–79: só registrar. Abaixo de 70: registrar como descartada, com motivo.
- Piso salarial: R$ 1.621,00 (salário mínimo nacional de 2026, Decreto 12.797/2025).
  Salário não informado fica como "a verificar" e não descarta sozinho.
- Região: Santa Cruz, RJ, até no máximo o Centro do Rio.
- Fonte: somente Indeed, por enquanto. Validação de 1 semana, até 12/12/2026.

## Como um fato vira VERIFICADO

1. O dado existe no ledger, com jk ou link exato, nota e motivo.
2. O mesmo dado aparece na aba VAGAS (mesma vaga, mesma nota) ou, para
   candidaturas, na confirmação do site da empresa e na área do candidato.
3. Divergência entre fontes vira registro em QUALIDADE_DOS_DADOS.md e, se
   afetar um resultado, vira issue de registro — nunca se escolhe em silêncio
   a fonte mais favorável.

## Fonte canônica

- Registro de execução: o ledger `vagas-avaliadas.md` e a planilha
  Muse_Registro_Operacional (abas VAGAS e EXECUÇÕES).
- Documentação pública futura: o GitHub. Os números do GitHub batem com o ledger
  na mesma data; se divergirem, o ledger vence.
- Gestão do dia a dia: o Notion (tarefas, status das candidaturas, prazos).
- Arquivo: o Drive (planilhas de registro e resumos na pasta Automações Muse).
- Regra: nunca copiar o mesmo número para os três destinos sem conferir se bate
  com o ledger. GitHub, Notion e Drive são projeções coordenadas, não três
  fontes concorrentes.

## Antes / depois não prova causa

- Uma mudança (novo termo de busca, novo corte, nova fonte) só tem efeito
  avaliado quando o padrão se repete em mais de uma semana e com a data da
  mudança registrada.
- Com uma semana de dados, qualquer afirmação de causa é NÃO VERIFICÁVEL.
- A inclusão dos termos de nível de entrada aconteceu antes da primeira
  checagem; não existe período "antes" medido. Não comparar contra um
  "antes" que nunca foi medido.

## O que é arquitetura proposta, não verificada

- Instrumentação com OpenTelemetry e SLO formal (Google SRE): proposta do
  Perplexity, não instalada nem verificada nos conectores atuais.
- Medição de tempo por etapa: proposta; hoje só existem durações aproximadas
  nas 3 primeiras checagens.
- GitHub Issues para acompanhamento de erros: em uso desde 5/12 — 5 issues
  criadas (#1–#5); 3 abertas (#1, #4, #5), 2 resolvidas (#2, #3).

## Privacidade

- PODE ir para o GitHub: cidade/região, e-mail, experiência na Ternium,
  formação, foto, piso salarial. Só incluir quando necessário; permitido não
  é obrigação de publicar.
- NÃO PODE ir para o GitHub: nome completo, telefone, CPF, data de nascimento,
  endereço completo, currículos completos em PDF.
- Campo não previsto: bloqueio até o responsável esclarecer.
- Senhas, tokens, cookies e credenciais: nunca em arquivo, em nenhum destino.
- Pasta MINHA VIDA no Drive: nunca entra no GitHub e não se altera, move ou
  exclui sem autorização explícita.
- Antes de tornar o repositório público: revisar arquivos e histórico de commits,
  porque o histórico também fica visível.
