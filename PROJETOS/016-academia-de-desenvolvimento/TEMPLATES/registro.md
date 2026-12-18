# Registro do cartão de curso — modelo

Este arquivo é um **modelo para copiar e preencher** a cada curso que entra na trilha de desenvolvimento. Ele serve para qualquer pessoa, em qualquer especialização: troque os espaços entre `< >` pelos seus valores e apague o que não se aplicar. Genérico aqui significa **adaptável**, nunca raso: o modelo já vem com a explicação do que cada campo significa, o porquê técnico de ele existir e um exemplo preenchido no fim.

## Para que serve este registro, em linguagem simples

Catálogo de curso gratuito é infinito e desordenado: a pessoa gasta o tempo escolhendo em vez de estudando, cai em curso pago disfarçado de gratuito, em link morto ou em conteúdo em inglês sem necessidade. O problema não é falta de curso — é falta de curadoria com critério fechado.

Este registro é o **cartão de cada curso da trilha**: o que ele é, onde está, em que idioma, quanto dura, por que ele entra na trilha e o que ele destrava. A trilha é ordenada — cada curso prepara o próximo, e o primeiro da lista é sempre o próximo passo. Quem estuda só clica e faz; quem cura garante que cada cartão foi verificado na página oficial. Sem carga horária nem cronograma impostos: material disponível, ritmo de quem estuda.

## Como preencher, campo a campo

Copie o bloco abaixo para cada curso da trilha, na ordem da trilha.

```markdown
# Cartão de curso — <POSIÇÃO NA TRILHA>

- Nome: <nome exato como está na plataforma>
- Plataforma: <plataforma oficial de quem produz o conteúdo>
- Link: <link verificado na página oficial em AAAA-MM-DD>
- Gratuito confirmado: <sim, verificado na página em AAAA-MM-DD>
- Idioma: <idioma do conteúdo; se não for o seu, por que mesmo assim>
- Duração: <carga declarada na página, ou "não declarada">
- Certificado: <existe? é selo de conclusão ou certificação?>
- Por que entra na trilha: <o que ele ensina que a especialização precisa>
- O que destrava: <projeto ou capacidade real que ele habilita>
- Progresso: <não iniciado / em andamento / concluído>
- Última revisão: <data em que link e gratuidade foram reconferidos>
```

- **Nome** e **plataforma**: o nome exato e a plataforma oficial da empresa ou universidade dona do conteúdo. Só plataforma oficial entra: curso republicado em site de terceiros pode estar desatualizado, incompleto ou virar isca de cadastro.
- **Link**: verificado na página oficial, nunca montado de memória. URL montada de memória é o defeito clássico de curadoria: parece certa, leva a página errada ou a lugar nenhum, e quem estuda perde o tempo que a curadoria existia para economizar.
- **Gratuito confirmado**: a gratuidade conferida na página, com data. Curso pago nunca entra, nem como sugestão — e curso que virou pago depois sai da lista na revisão, porque nada fica gratuito por inércia.
- **Idioma**: o idioma real do conteúdo. Português primeiro; inglês só quando não há equivalente e com a importância declarada no cartão, para a decisão de encarar o idioma ser consciente, não surpresa na primeira aula.
- **Duração**: a carga declarada na página, ou "não declarada" quando a página não diz. Duração serve para a pessoa encaixar o curso na própria rotina — não vira cronograma imposto nem meta de horas.
- **Certificado**: se existe e o que ele é. Selo de conclusão não é certificação profissional, e o cartão diz isso quando importa, para ninguém contar com um documento que o mercado não reconhece como certificação.
- **Por que entra na trilha**: a ligação entre o curso e a especialização escolhida. Curso bom fora da especialização não entra: trilha não é coleção de cursos interessantes, é sequência que constrói uma capacidade.
- **O que destrava**: o projeto ou a capacidade real que o curso habilita. É o campo que separa trilha de lista de desejos: se nada concreto é destravado, o curso é entretenimento, e entretenimento não precisa de curadoria.
- **Progresso**: não iniciado, em andamento ou concluído — simples de propósito. Progresso detalhado demais vira trabalho de manutenção maior que o estudo.
- **Última revisão**: quando link vivo e gratuidade foram reconferidos. A revisão é mensal: catálogo muda, e gratuidade e link valem na data da verificação.

## O mecanismo por trás do registro (técnico)

O mecanismo é **critério fechado com verificação na fonte**. Fechado: só gratuito, só plataforma oficial, português primeiro, trilha ordenada por dependência — cada curso prepara o próximo, então a ordem é parte do conteúdo, não preferência estética. Verificação na fonte: gratuidade, idioma, duração e certificado são confirmados na página oficial do curso, e o que não foi confirmado não aparece como fato no cartão. A revisão mensal é o fechamento do ciclo: link morto ou curso que virou pago sai da trilha, e o próximo passo volta a ser o primeiro cartão válido. Sem revisão, a trilha apodrece em silêncio e a pessoa descobre o link morto na hora de estudar.

## Limites, com caso concreto

- Curadoria não garante aprendizado nem certificado com valor de mercado. Caso concreto: curso gratuito oficial concluído com selo de conclusão pode não valer nada num processo seletivo que pede certificação — o cartão declara a natureza do certificado para a expectativa ser correta, mas quem decide o peso dele é o mercado, não a curadoria.
- Gratuidade e link valem na data da verificação. Entre revisões, um curso pode virar pago ou sair do ar; o cartão mostra a data da última conferência para esse risco ser visível, não escondido.
- Trilha ordenada pressupõe a especialização escolhida. Se a especialização mudar, a trilha inteira é refeita — reaproveitar cartões soltos de outra trilha recria a coleção desordenada que o método existe para evitar.

## Exemplo preenchido

Valores ilustrativos, com nome e plataforma fictícios, para mostrar o nível de detalhe esperado — não são dados de ninguém nem um curso real:

```markdown
# Cartão de curso — 1º da trilha de orquestração de agentes

- Nome: Fundamentos de Prompt para Fluxos com Agentes (curso fictício deste exemplo)
- Plataforma: Escola Exemplo de Tecnologia (plataforma fictícia deste exemplo)
- Link: https://exemplo.invalid/cursos/fundamentos-de-prompt (link fictício; num cartão real, o link verificado na página oficial em 2026-01-15)
- Gratuito confirmado: sim, verificado na página em 2026-01-15
- Idioma: português
- Duração: carga declarada na página: 4 horas
- Certificado: selo de conclusão, não é certificação profissional
- Por que entra na trilha: fundamentos de prompt e fluxo antes de qualquer automação própria
- O que destrava: escrever a primeira skill própria com portões de aprovação
- Progresso: em andamento
- Última revisão: 2026-01-15
```

## Regras deste registro

- **Só gratuito, só plataforma oficial.** Pago não entra nem como sugestão; virou pago, sai na revisão.
- **Link verificado na página**, nunca montado de memória, com data da verificação.
- **Português primeiro**; outro idioma só sem equivalente e com importância declarada.
- **Evidência de conclusão da curadoria:** cada cartão com link e gratuidade verificados na página oficial, com data. Cartão sem verificação datada não entra na trilha como fato.
- **Sem cronograma imposto.** A trilha ordena o caminho; o ritmo é de quem estuda.
