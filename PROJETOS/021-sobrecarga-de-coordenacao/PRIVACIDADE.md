# PRIVACIDADE.md — O que nunca entra em arquivo público

Este arquivo declara a fronteira de privacidade do método de sobrecarga de coordenação: o método é público e reproduzível; a sua operação — recurso real disputado, estado real da fila, sinais reais, decisões de prioridade do seu dono — é privada. Serve para quem for publicar a própria adaptação (ou contribuir com este projeto) não vazar dado de operação disfarçado de exemplo, e para quem opera saber onde cada dado mora. Registro de sobrecarga merece cuidado redobrado: ele documenta, com data, onde o critério afrouxou e qual número estava errado — informação legítima para o dono, e munição desnecessária para qualquer outra pessoa.

## O que nunca entra em arquivo público

- **Configuração preenchida:** recurso real disputado, endereço do estado externo real, critério real da sua operação, canal real de aviso e nome do dono da decisão de prioridade. O público é o modelo com placeholders ([`CONFIG.example.yaml`](CONFIG.example.yaml)).
- **Registro real de sinais, degraus e avaliações:** datas reais de afrouxamento de critério, números reais corrigidos, frentes reais pausadas, ideias reais congeladas e decisões reais de prioridade. O público é o modelo com exemplo fictício ([`TEMPLATES/registro.md`](TEMPLATES/registro.md)).
- **Estado real da fila:** quantos itens estão prontos, em andamento e esperando na sua operação, e qual é o total. Número de operação publicado vira compromisso público que você não assumiu — e envelhece no dia seguinte.
- **Dado de terceiro lido no caminho:** nome de cliente, fornecedor, colega ou qualquer pessoa citada num item, numa frente pausada ou numa decisão de prioridade. O método coordena trabalho; dado pessoal que aparece no trabalho é tratado no registro privado, nunca despejado em exemplo público.
- **Credencial de qualquer tipo:** senha, token, chave ou cookie de sessão — nem "de mentira" com formato real. Se uma fonte exige segredo, ele mora no cofre ou na variável de ambiente; em arquivo, no máximo a referência a onde o segredo mora.
- **Documento pessoal, mesmo como exemplo:** CPF, telefone, endereço ou conta só aparecem mascarados com X (por exemplo `XXX.XXX.XXX-XX`), nunca com dígito real nem fictício plausível. Biografia também é dado pessoal: exemplo de pessoa ou de operação é fictício, de outra trajetória, e declarado.

## O que pode entrar

- O método: os quatro sinais, os seis degraus, as regras de subida, avaliação e aviso, os limites e os testes — sem os seus valores.
- Exemplo preenchido fictício e declarado como fictício, com operação, números e datas inventados que não identificam ninguém — como a feira de artesanato fictícia deste projeto, com 60 fichas inventadas.
- Medição apenas agregada e datada, quando fizer sentido publicar (por exemplo, quantas ocorrências de sobrecarga foram corrigidas num período, com denominador), sem o dado específico de cada registro — e nunca número inventado para ilustrar.
- Lição aprendida generalizada: "limitar frentes resolveu o que externalizar não resolveu" ensina o método sem expor a sua fila, o seu recurso nem o seu dono.

## Onde fica cada dado

| Dado | Onde mora | Quem vê |
|---|---|---|
| Método, modelos e configuração de exemplo | Repositório público (esta pasta) | Qualquer pessoa |
| Configuração preenchida e estado externo real | Ambiente privado de quem opera | Dono e agente dele |
| Registro de sinais, degraus, avisos e avaliações | Registro privado de quem opera | Dono e agente dele |
| Fila de escopo novo real e decisões de prioridade | Ambiente privado de quem opera | Dono e agente dele |
| Credencial de fonte que exige segredo | Cofre ou variável de ambiente | Só o processo que precisa dela |
| Dado pessoal lido no caminho do trabalho | Registro privado, pelo tempo necessário | Dono e agente dele |

## Exemplo que reprova e versão que passa (fictício)

Reprova — registro "de exemplo" com operação real disfarçada:

```text
sinal: critério afrouxou na entrega do cliente real, nomeado
estado: números reais da fila desta semana, com o total real
decisão: prioridade real decidida pelo dono, com o projeto que esperou nomeado
```

Passa — o mesmo método, sem operação de ninguém:

```text
sinal: critério virado "a descrição parece boa" numa feira de artesanato fictícia
estado: 36 fichas prontas conferidas + 12 em andamento + 12 na fila = 60 fichas fictícias
decisão: escada parada no degrau 3, com o motivo de não subir registrado
```

Os dois textos ensinam o mesmo método; só o segundo pode ser público.

## Como conferir antes de publicar

1. Varredura por tipo: procurar no texto documento formatado, telefone formatado, endereço de e-mail, caminho local absoluto ou de workspace pessoal e qualquer credencial — exemplo de documento só com máscara X.
2. Varredura de operação: procurar nome real de recurso, cliente, fornecedor, pessoa, número real da fila e data ou horário de ocorrência real. Achou, troca por fictício declarado ou remove.
3. Leitura de volta: reler o arquivo publicado como um estranho leria e perguntar "dá para identificar uma pessoa, uma operação ou uma fila real daqui?". Se dá, não está pronto.
4. Conferir o registro adaptado antes de compartilhar: exemplo fictício trocado pelos seus números reais é registro de operação, não modelo — mesmo que os nomes tenham sido removidos, número real com data real identifica a operação para quem a conhece.

## Se vazar

Remover do arquivo atual é só o primeiro passo: histórico de commits, cópias já baixadas e caches podem manter o conteúdo acessível. Por isso a conferência é antes de publicar. Se o vazamento incluir credencial, ela se considera comprometida: revogar e trocar na fonte, não só apagar do texto. Se incluir dado pessoal de terceiro ou estado real da operação, avisar o dono e registrar o ocorrido no registro privado, com o que vazou, onde e quando foi removido — sem repetir o dado vazado no próprio registro do vazamento.
