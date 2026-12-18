# TEMPLATES/registro.md — Registro de afirmações, conferências, regras e vereditos

Modelo de registro do protocolo: onde cada afirmação relevante, conferência, atualização de estado, correção virada regra e veredito de verificador independente ficam anotados de forma enxuta — fato + onde conferir. Serve para a próxima sessão, outra frente ou outra pessoa continuar sem reconstruir contexto, e para medir se o protocolo está sendo cumprido. O registro real é privado; aqui só o modelo e um exemplo fictício preenchido.

## O que registrar

- **Afirmação relevante:** número, contagem, status ou "está feito" que alguém pode usar para decidir, com o rótulo (fato conferido, inferência, proposta, não conferido) e, quando conferida, a fonte e a data da conferência.
- **Conferência posterior:** afirmação que nasceu "não conferido" e foi conferida depois, com o resultado — confirmada ou divergente da fonte, e o valor corrigido.
- **Atualização de estado:** mudança de número-fonte, decisão ou distinção registrada no estado externo, com quem atualizou e se foi no mesmo ciclo.
- **Correção virada regra:** correção do dono registrada como regra, com alcance e a partir de quando vale.
- **Veredito independente:** o que o verificador conferiu contra a fonte, o que ficou fora (amostragem declarada), erros encontrados e reconferência dos corrigidos.

## Modelo de linha de ocorrência

```text
- <data> · <tipo: afirmação/conferência/estado/regra/veredito> ·
  <afirmação ou fato, com número e denominador> ·
  rótulo: <fato conferido/inferência/proposta/não conferido> ·
  fonte: <onde conferir, ou "sem conferência ainda"> ·
  estado atualizado: <sim, no mesmo ciclo / não, motivo> ·
  quem: <quem afirmou/executou/verificou>
```

## Definição dos campos

- **Data:** o dia da ocorrência, não o dia em que alguém lembrou de registrar. Registro atrasado declara o atraso.
- **Tipo:** afirmação, conferência, estado, regra ou veredito — é o que permite contar depois quantas afirmações nasceram conferidas, quantas "não conferido" foram conferidas depois e quantas atualizações foram no mesmo ciclo.
- **Afirmação ou fato:** o número com o denominador explícito (154 catalogados de 228 livros, não só "154"), a decisão ou a distinção, em uma frase.
- **Rótulo:** fato conferido só com fonte apontável; inferência com pressupostos declarados na linha ou no texto dela; proposta como proposta; não conferido quando não houve leitura da fonte.
- **Fonte:** o lugar exato onde conferir — planilha, arquivo relido, contagem física, sistema consultado. "Memória" e "relato anterior" não são fonte e, se forem a origem, a linha diz "sem conferência ainda".
- **Estado atualizado:** sim no mesmo ciclo é o padrão; não exige motivo registrado e vira pendência visível, não esquecimento.
- **Quem:** quem afirmou, executou ou verificou. No veredito, quem verificou não pode ser quem executou — a linha precisa permitir conferir isso.

## Exemplo preenchido (fictício)

Biblioteca comunitária fictícia catalogando doações; coordenadora fictícia como dona do trabalho. Linhas reais do formato, caso e números inventados:

```text
- 2026-04-06 · afirmação · 240 livros recebidos, 180 catalogados,
  faltam 60 · rótulo: não conferido · fonte: sem conferência ainda
  (relato de cabeça) · estado atualizado: sim, no mesmo ciclo
  (relato registrado como não conferido) · quem: voluntária de plantão
- 2026-04-06 · conferência · 240 itens físicos, 12 revistas fora do
  acervo; denominador corrigido de 228 livros; 154 catalogados
  conferidos, 26 em andamento, 48 aguardando (154 + 26 + 48 = 228);
  o 180 relatado era 154 + 26 · rótulo: fato conferido · fonte:
  contagem física das caixas + planilha de registro · estado
  atualizado: sim, no mesmo ciclo · quem: equipe de catalogação
- 2026-04-06 · regra · revista não entra no total de livros; vale para
  toda a catalogação a partir do registro · rótulo: fato conferido ·
  fonte: caderno de regras do projeto · estado atualizado: sim, no
  mesmo ciclo · quem: coordenadora (correção) / equipe (registro)
- 2026-04-06 · regra · "catalogado" exige ficha completa, etiqueta e
  prateleira; ficha sozinha é em andamento · rótulo: fato conferido ·
  fonte: caderno de regras do projeto · estado atualizado: sim, no
  mesmo ciclo · quem: coordenadora (correção) / equipe (registro)
- 2026-04-06 · afirmação · no ritmo da primeira semana, a catalogação
  termina em três semanas · rótulo: inferência (pressuposto: ritmo de
  caixas por semana igual ao da primeira semana) · fonte: planilha de
  registro, contagem de 2026-04-06 · estado atualizado: sim, no mesmo
  ciclo · quem: coordenadora
- 2026-04-11 · estado · duas voluntárias em paralelo só com a mesma
  planilha atualizada no mesmo ciclo e caixas nomeadas; soma do dia
  fechou sem item contado duas vezes · rótulo: fato conferido ·
  fonte: planilha de registro · estado atualizado: sim, no mesmo
  ciclo · quem: as duas voluntárias
- 2026-04-27 · conferência · 190 catalogados, 14 em andamento, 24
  aguardando (190 + 14 + 24 = 228) · rótulo: fato conferido · fonte:
  planilha de registro + contagem na prateleira · estado atualizado:
  sim, no mesmo ciclo · quem: equipe de catalogação
- 2026-04-27 · veredito · leitura de volta de 38 fichas (20% de 190)
  contra livro, etiqueta e prateleira; 2 erros de prateleira
  encontrados, corrigidos e reconferidos 2 de 2; restante fora da
  amostra declarado · rótulo: fato conferido · fonte: fichas, livros
  e prateleiras conferidos · estado atualizado: sim, no mesmo ciclo ·
  quem: voluntário que não catalogou o lote (verificador independente)
- 2026-04-27 · afirmação · lista pública de 190 títulos publicada com
  o nome da biblioteca, após o veredito acima · rótulo: fato conferido
  · fonte: lista publicada relida após publicar + planilha de registro
  · estado atualizado: sim, no mesmo ciclo · quem: coordenadora
```

Resumo agregado fictício do período, contado das linhas do registro completo (não só das linhas acima): 96 afirmações numéricas ou de status registradas — 71 fato conferido, 17 inferência rotulada, 8 proposta; 9 nasceram "não conferido" e foram conferidas depois, 9 de 9, com 4 divergindo da fonte (depois de conferidas, dentro dos 71 fatos conferidos: 62 + 9 = 71); 57 de 60 mudanças de status atualizaram a planilha no mesmo ciclo, 3 atrasadas detectadas e registradas; 3 correções da coordenadora viraram 3 regras registradas (as duas acima e "lista pública só após verificador independente").

## Regras do registro

- Linha sem rótulo ou sem fonte não está completa: fato conferido exige fonte apontável; sem conferência, o rótulo é "não conferido" e a fonte é "sem conferência ainda".
- Número sempre com denominador quando houver total: "190 de 228", não só "190". Percentual sem denominador é número sem fonte.
- Registro é enxuto: fato + onde conferir. Transcrever documento inteiro para o registro cria segunda cópia que diverge da fonte.
- Quem executa registra no mesmo ciclo; registro atrasado declara o atraso em vez de fingir a data certa.
- Veredito declara o que foi conferido e o que ficou fora. Amostragem sem declaração vira "conferi tudo" falso.
- O registro real fica fora de arquivo público: números reais, decisões e regras internas são operação de quem usa. Público é o modelo e o exemplo fictício declarado.
