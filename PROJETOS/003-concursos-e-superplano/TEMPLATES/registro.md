# Registro de concursos monitorados — modelo

Este arquivo é um **modelo para copiar e preencher** a cada concurso acompanhado. Ele serve para qualquer pessoa, em qualquer estado e nível: troque os espaços entre `< >` pelos seus valores e apague o que não se aplicar. Genérico aqui significa **adaptável**, nunca raso: o modelo já vem com a explicação do que cada campo significa, o porquê técnico de ele existir e um exemplo preenchido no fim.

## Para que serve este registro, em linguagem simples

Concurso público tem prazo para tudo: pedir isenção, se inscrever, pagar a taxa, fazer a prova. Perder um prazo por não ter visto é o fracasso mais comum — e o mais evitável. Ao mesmo tempo, site agregador mistura concurso com inscrição aberta, concurso que ainda vai abrir e concurso só anunciado, sem edital. Contar tudo junto infla a lista e esconde o que exige ação hoje.

Este registro é a **lista conferida**: uma linha por concurso, com os dados confirmados no edital oficial e a situação real na data da conferência. É dele que saem os avisos de prazo e a decisão de onde se inscrever. O plano de estudos (o superplano em checklist, do fundamento ao nível da prova) é outro arquivo; este registro guarda os concursos, não o estudo.

## Como preencher, campo a campo

Copie a tabela abaixo e acrescente uma linha por concurso. Abaixo dela, a explicação de cada coluna.

```markdown
| concurso (órgão) | cargo | vagas | remuneração | carga horária | inscrição até | isenção até | taxa | prova | lotação | edital | situação | alinhamento |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| <órgão> | <cargo> | <nº ou cadastro de reserva> | <valor do edital> | <h/semana> | <data e hora> | <data ou "sem isenção"> | <valor> | <data ou "a definir"> | <cidade/unidades> | <link oficial> | <aberta hoje / abre depois / anunciado sem edital> | <motivo do ranking> |
```

- **concurso (órgão)** e **cargo**: quem contrata e para qual função. Só entram cargos que fazem sentido para a sua formação e experiência reais, definidos antes de listar.
- **vagas**, **remuneração** e **carga horária**: copiados do edital, não do agregador. Cadastro de reserva é registrado como cadastro de reserva — não vira número de vagas.
- **inscrição até** e **isenção até**: data e hora exatas do edital. A isenção costuma vencer bem antes da inscrição; é o prazo que mais se perde por falta de aviso. Se não há isenção, escreva "sem isenção" em vez de deixar vazio.
- **taxa**: o valor da inscrição. Inscrição e pagamento só acontecem com decisão expressa do candidato; o registro mostra o custo antes da decisão, não depois.
- **prova**: data prevista no edital, ou "a definir". Data de prova é o que ancora o cronograma de estudos quando um concurso é escolhido.
- **lotação**: onde o aprovado vai trabalhar. Lotação "em qualquer unidade do estado" conflita com não poder mudar de cidade — esse conflito é sinalizado no alinhamento, não descoberto depois da aprovação.
- **edital**: link para o documento oficial da banca/órgão. É a fonte que manda: agregador serve para descobrir, edital serve para confirmar. Linha sem edital confirmado não é fato, é pista.
- **situação**: inscrição efetivamente aberta hoje, abre depois, ou anunciado sem edital. As três situações nunca se somam num total só: o cabeçalho de contagem tem que bater com a lista separada por situação.
- **alinhamento**: por que este concurso está nesta posição do ranking — formação exigida atendida de verdade, lotação compatível, prazo viável, custo. Ranking com motivo, não só nota: nota sem motivo não permite discordar nem decidir.

## O mecanismo por trás do registro (técnico)

Duas fontes, dois papéis: **agregador descobre, edital confirma**. Cada linha nasce de uma pista no agregador e só vira registro depois de conferida no edital oficial; divergência entre os dois é registrada como divergência, com a data, e vale o edital. A atualização roda em ciclo fixo (por exemplo, a cada 4 dias) e o aviso é por prazo: fim de isenção, fim de inscrição, pagamento da taxa e local de prova são avisados com antecedência, a partir das datas desta tabela. Quando um concurso é escolhido, o superplano base é recalibrado para a banca dele — as bandeiras de prioridade por recorrência (vermelha "quase sempre", amarela "cai muito", verde "só a base", azul "raro") são estimativa qualitativa até serem calibradas com provas reais daquela banca, e o registro do concurso escolhido é o que fixa banca, data e conteúdo programático dessa calibração.

## Limites, com caso concreto

- O registro não promete aprovação nem vaga; ele organiza prazo e decisão. Caso concreto: concurso perfeitamente alinhado, com inscrição paga no prazo, ainda pode ter prova adiada ou edital retificado — a fonte oficial manda, e prazos são reconfirmados antes de qualquer pagamento.
- Edital retificado muda data, taxa e até requisito. Linha conferida há dois ciclos pode estar desatualizada; por isso cada atualização reconfere os concursos abertos no edital, não só acrescenta novos.
- Requisito "atendido" só é afirmado depois de conferir o edital. Diploma parecido, curso em andamento ou experiência vizinha não contam como requisito cumprido neste registro.

## Exemplo preenchido

Valores ilustrativos, para mostrar o nível de detalhe esperado — não são dados de ninguém:

```markdown
| concurso (órgão) | cargo | vagas | remuneração | carga horária | inscrição até | isenção até | taxa | prova | lotação | edital | situação | alinhamento |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Instituto Exemplo | Técnico de laboratório | 4 | R$ 3.200 | 40 h/semana | 2026-02-10 23:59 | 2026-01-20 | R$ 95 | 2026-04-19 | Cidade Exemplo | <link oficial do edital> | aberta hoje | formação exigida atendida; lotação na cidade; prazo viável — prioridade 1 |
| Prefeitura Exemplo | Agente administrativo | cadastro de reserva | R$ 2.100 | 40 h/semana | 2026-03-01 16:00 | sem isenção | R$ 99 | a definir | qualquer unidade do estado | <link oficial do edital> | abre depois (inscrição a partir de 2026-02-01) | requisito atendido, mas lotação em qualquer unidade conflita com não mudar de cidade — sinalizado |
| Órgão Exemplo | Técnico de manutenção | não divulgado | não divulgado | não divulgado | — | — | — | — | não divulgada | sem edital publicado | anunciado sem edital | só pista de agregador; não entra na contagem de abertos |
```

## Regras deste registro

- **Contagem separada por situação.** "Abertos hoje", "abrem depois" e "anunciados sem edital" são três números; somá-los num total só é o erro que este registro existe para evitar.
- **Edital manda.** Dado que só existe no agregador é marcado como não confirmado até aparecer no documento oficial.
- **Prazo com hora.** "Até dia 10" não basta quando o edital diz 23:59 ou 16:00; a hora faz parte do prazo.
- **Evidência de conclusão do ciclo:** lista relida contra os editais oficiais na data da atualização, com a contagem por situação batendo com as linhas. Atualização sem essa conferência não é declarada pronta.
- **Decisão de inscrição é do candidato.** O registro prepara a decisão com custo, prazo e alinhamento; não inscreve nem paga por conta própria.
