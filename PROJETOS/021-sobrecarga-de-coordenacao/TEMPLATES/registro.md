# TEMPLATES/registro.md — Registro de sinais, degraus e avaliações

Este arquivo é o modelo de registro do método: onde cada sinal detectado, degrau aplicado, aviso ao dono e avaliação fica gravado fora da cabeça de quem coordena. Serve para provar depois que a correção aconteceu, com qual evidência ela subiu ou parou, e para a próxima sobrecarga começar do aprendizado da anterior em vez de começar do zero. Sem registro, a escada vira memória de quem coordenou — exatamente a fonte que o degrau 1 declarou não confiável.

## O que registrar

- **Detecção:** data, sinal nomeado como fato conferível e a conferência que o confirmou (critério comparado item a item, evidência exigida, número contado na fonte, frentes listadas por recurso). Suspeita não confirmada também entra, com a conferência feita: suspeita repetida sem fato é informação sobre o processo.
- **Degrau aplicado:** qual degrau, o que foi feito concretamente e o estado contado na fonte no momento da aplicação, com os números fechando (prontos conferidos + em andamento + na fila = total).
- **Aviso ao dono:** data, canal e conteúdo essencial — sinal, degrau e efeito esperado. Aviso sem registro não prova que o dono foi avisado; correção sem aviso não está completa.
- **Avaliação:** depois da janela declarada, os mesmos sinais remedidos na mesma fonte e com o mesmo denominador, e a decisão: resolveu e a escada para aqui, ou não resolveu e sobe exatamente um degrau, com o sinal persistente nomeado como fato.
- **Não-subida:** quando a escada para, o motivo de não subir aos degraus seguintes também é registrado. Parar é decisão, não esquecimento — e o motivo registrado é o que impede a próxima pessoa de subir por precaução ou de achar que faltou coragem.

## Modelo de linha de ocorrência

```text
<data> · sinal: <fato conferível> · conferência: <como foi confirmado> ·
degrau aplicado: <número e ação concreta> · estado na fonte:
<prontos conferidos> + <em andamento> + <na fila> = <total> ·
aviso ao dono: <data e canal> · avaliação em <data>: <sinais remedidos> ·
decisão: <parar aqui / subir ao degrau N, com o motivo>
```

## Definição dos campos

- **Sinal:** o fato, não a impressão. "5 fichas prontas sem leitura de volta" é sinal; "o trabalho está confuso" não é. Se não dá para conferir, não é sinal ainda — é suspeita, e entra como suspeita com a conferência que a confirmou ou não.
- **Conferência:** o procedimento que transformou suspeita em fato, repetível por outra pessoa: quais itens foram comparados com o critério, qual número foi contado em qual fonte, quais frentes foram listadas sobre qual recurso.
- **Degrau aplicado:** número e ação, nunca só o número. "Degrau 2" sozinho não diz o que pausou; "degrau 2: cerâmica ativa, tecido, madeira e papel pausadas com estado registrado e ordem de retomada escrita" diz.
- **Estado na fonte:** os números contados no momento, com o fechamento aritmético explícito e o denominador declarado. Número sem denominador não permite comparar avaliações; total que muda sem registro invalida a comparação.
- **Aviso ao dono:** prova de que a correção não foi silenciosa. Data e canal bastam no registro; o conteúdo essencial é sinal, degrau e efeito esperado.
- **Avaliação e decisão:** a remedida dos mesmos sinais depois da janela, e a decisão que ela sustenta. Avaliação que não remede sinal nenhum é opinião registrada com data — não vale como avaliação.

## Exemplo preenchido (fictício)

Feira de artesanato fictícia, catálogo digital único com 60 fichas de produtos fictícios, 4 frentes sobre o mesmo catálogo e relato de cabeça de 48 fichas prontas. Janela de avaliação combinada: 1 dia de trabalho por degrau. Aviso ao dono fictício da feira por mensagem no fim do dia.

```text
2026-03-02 · sinal: os quatro sinais confirmados — critério virado "a
descrição parece boa", 5 fichas prontas sem leitura de volta, número 48
copiado do relato anterior, 4 frentes (cerâmica, tecido, madeira e papel)
no mesmo catálogo · conferência: critério escrito comparado item a item,
evidência de leitura exigida das 5 fichas, contagem feita no catálogo,
frentes listadas por recurso · degrau aplicado: 1 — estado externalizado
num quadro e contado na fonte: 38 marcadas prontas, 10 em andamento, 12 na
fila, fechando 38 + 10 + 12 = 60, com o relato de 48 explicado como
38 + 10; conferidas as 5 sem leitura, 3 certas e 2 de volta para em
andamento · estado na fonte: 36 prontas conferidas + 12 em andamento +
12 na fila = 60 · aviso ao dono: 2026-03-02, mensagem no fim do dia, com o
número corrigido de 48 para 36 e o motivo · avaliação em 2026-03-03:
número e critério batendo, mas as 4 frentes ainda se sobrescrevendo no
catálogo · decisão: subir ao degrau 2, porque o degrau 1 não resolveu a
disputa pelo recurso.

2026-03-03 · sinal persistente: 4 frentes ativas no mesmo catálogo, acima
do limite de 1 · degrau aplicado: 2 — cerâmica ativa; tecido, madeira e
papel pausadas com estado registrado e ordem de retomada escrita nessa
sequência · estado na fonte: 36 prontas conferidas + 12 em andamento +
12 na fila = 60 · aviso ao dono: 2026-03-03, mensagem no fim do dia ·
avaliação em 2026-03-04: frentes dentro do limite, mas a ideia de vídeos
das peças tentou entrar como quinta frente · decisão: subir ao degrau 3,
porque limitar as frentes existentes não fecha a porta ao escopo novo.

2026-03-04 · sinal persistente: escopo novo tentando entrar na execução
corrente · degrau aplicado: 3 — ideia dos vídeos registrada na fila de
ideias, com contexto e condição de revisão, fora da execução e fora das
60 fichas · estado na fonte: 40 prontas conferidas + 9 em andamento +
11 na fila = 60 · aviso ao dono: 2026-03-04, mensagem no fim do dia ·
avaliação em 2026-03-06: 45 prontas conferidas + 6 em andamento + 9 na
fila = 60, leitura de volta em 9 de 9 fichas novas prontas, número
relatado igual ao contado na fonte, 1 frente ativa no catálogo ·
decisão: parar no degrau 3 — sinais ausentes na remedida; degrau 4 não
subido porque a contagem diária das 60 fichas leva cerca de 5 minutos,
barata demais para pagar um script ainda; degrau 5 não subido porque, com
1 frente ativa, não há coordenação para dividir; degrau 6 não subido
porque a prioridade já estava decidida pelo dono, sem conflito para
escalar.
```

Repare no que o exemplo prova e no que ele não prova. Prova: cada subida tem avaliação anterior com sinal persistente nomeado, cada degrau tem aviso no mesmo dia, os números fecham em 60 em todas as linhas e a parada tem motivo registrado degrau a degrau. Não prova que o método funciona em qualquer operação: é um caso fictício, com números inventados para ensinar o formato. A prova do seu caso é o seu registro acumulado, com os seus números contados na sua fonte.

## Regras do registro

- Registro é escrito no mesmo ciclo do fato: sinal detectado, degrau aplicado, aviso enviado e avaliação feita entram no dia em que acontecem. Registro reconstruído de memória no fim da semana é o sinal do número copiado aplicado ao próprio método.
- Número do registro é contado na fonte no momento da linha, nunca copiado da linha anterior. Se o total mudar — item entrou ou saiu do escopo por decisão registrada — a mudança entra na linha com o motivo, para o denominador continuar comparável.
- Linha de ocorrência não se apaga nem se reescreve para parecer melhor. Correção de registro é linha nova que referencia a anterior: histórico editado destrói exatamente a evidência que o registro existe para guardar.
- Registro real da sua operação é privado: estado real da fila, números reais, recurso real e decisões do seu dono ficam fora de arquivo público. O público é este modelo com exemplo fictício declarado — fronteira completa em [`../PRIVACIDADE.md`](../PRIVACIDADE.md).
- Quem coordena não é o único leitor: o registro precisa ser legível por outra pessoa ou agente sem explicação oral. Linha que só o autor entende é cabeça escrita, não estado externo.
