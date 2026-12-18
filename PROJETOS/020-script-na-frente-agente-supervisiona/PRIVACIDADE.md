# PRIVACIDADE.md — O que nunca entra em arquivo público

Este arquivo declara a fronteira de privacidade do desenho "script na frente, agente supervisiona": o método é público e reproduzível; a sua operação — superfícies reais, valores esperados, registros de passagem e desfechos — é privada. Serve para quem for publicar a própria adaptação (ou contribuir com este projeto) não vazar dado de operação disfarçado de exemplo, e para quem opera saber onde cada dado mora.

## O que nunca entra em arquivo público

- **Configuração preenchida:** superfícies reais com endereço, valores esperados, fonte de verdade, cadência e comando de despertar do seu ambiente. O público é o modelo com placeholders ([`CONFIG.example.yaml`](CONFIG.example.yaml)).
- **Registro de passagens e desfechos:** horários reais, divergências reais, decisões comerciais, indisponibilidades e o que o agente fez em cada despertar. O público é o modelo com exemplo fictício ([`TEMPLATES/registro.md`](TEMPLATES/registro.md)).
- **Dado coletado de superfície:** nome de cliente, pedido, comentário, mensagem ou qualquer dado pessoal que a coleta ou o agente tenham lido. O script coleta fato de conferência; dado pessoal lido no caminho é tratado no registro privado, nunca despejado em saída pública.
- **Credencial de qualquer tipo:** senha, token, chave ou cookie de sessão — nem "de mentira" com formato real. Se uma fonte exige segredo, ele mora no cofre ou na variável de ambiente; em arquivo, no máximo a referência a onde o segredo mora.
- **Documento pessoal, mesmo como exemplo:** CPF, telefone, endereço ou conta só aparecem mascarados com X (por exemplo `XXX.XXX.XXX-XX`), nunca com dígito real nem fictício plausível. Biografia também é dado pessoal: exemplo de pessoa é fictício, de outra trajetória, e declarado.

## O que pode entrar

- O método: regras do desenho, tipos de comparação, códigos de saída, fluxo, limites e testes — sem os seus valores.
- Script modelo comentado, só com placeholders e autoteste sobre dados fictícios declarados.
- Exemplo preenchido fictício e declarado como fictício, com loja, valores e tempos inventados que não identificam ninguém.
- Medição apenas agregada e datada, quando fizer sentido publicar (por exemplo, taxa de silêncio de um período com denominador), sem o dado específico de cada registro — e nunca número inventado para ilustrar.

## Onde fica cada dado

| Dado | Onde mora | Quem vê |
|---|---|---|
| Método, modelo de script e configuração de exemplo | Repositório público (esta pasta) | Qualquer pessoa |
| Configuração preenchida e arquivo de estado | Ambiente privado de quem opera | Dono e agente dele |
| Registro de passagens, desfechos e auditorias | Registro privado de quem opera | Dono e agente dele |
| Credencial de fonte que exige segredo | Cofre ou variável de ambiente | Só o processo que precisa dela |
| Dado pessoal lido de superfície | Registro privado, pelo tempo necessário | Dono e agente dele |

## Exemplo que reprova e versão que passa (fictício)

Reprova — configuração "de exemplo" com operação real disfarçada:

```text
superfície: página de preços da minha loja (endereço real)
esperado: preço real vigente, margem e fornecedor nomeados
registro: divergência real de ontem, com cliente e pedido citados
```

Passa — o mesmo método, sem operação de ninguém:

```text
superfície: página de preços de uma loja fictícia de bicicletas
esperado: R$ 180, valor inventado para o exemplo
registro: passagem fictícia com divergência inventada, sem cliente nem pedido
```

Os dois textos ensinam o mesmo desenho; só o segundo pode ser público.

## Como conferir antes de publicar

1. Varredura por tipo: procurar no texto documento formatado, telefone formatado, endereço de e-mail, caminho local absoluto ou de workspace pessoal e qualquer credencial — exemplo de documento só com máscara X.
2. Varredura de operação: procurar nome real de superfície, cliente, fornecedor, valor real vigente e data/horário de operação real. Achou, troca por fictício declarado ou remove.
3. Leitura de volta: reler o arquivo publicado como um estranho leria e perguntar "dá para identificar uma pessoa, uma loja ou uma operação real daqui?". Se dá, não está pronto.
4. Conferir o script modelo adaptado antes de compartilhar: placeholder trocado pelo seu endereço real é configuração preenchida, não modelo.

## Se vazar

Remover do arquivo atual é só o primeiro passo: histórico de commits, cópias já baixadas e caches podem manter o conteúdo acessível. Por isso a conferência é antes de publicar. Se o vazamento incluir credencial, ela se considera comprometida: revogar e trocar na fonte, não só apagar do texto. Se incluir dado pessoal de terceiro, avisar o dono da operação e registrar o ocorrido no registro privado, com o que vazou, onde e quando foi removido.
