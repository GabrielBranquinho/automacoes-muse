# Scripts do monitoramento de imóveis — código executável do projeto 002

## O que é, em linguagem simples

O método do projeto 002 (ver [`../README.md`](../README.md) e
[`../SKILL.md`](../SKILL.md)) diz como pesquisar, registrar e comparar
anúncios rodada a rodada. Este script faz a conferência mecânica do
registro: conta os achados por categoria, soma o custo total (preço +
condomínio + IPTU) quando os três valores existem, classifica em relação ao
teto que você configurou e reprova achado sem preço ou sem link. Item com
custo incompleto fica "a confirmar" — soma conhecida não é custo, e
classificar no escuro é exatamente o erro que o método existe para evitar.

O script não acessa portal, não contata anunciante e não agenda visita.
Roda só com a biblioteca padrão do Python 3.12 e nunca escreve arquivo.

## Como usar

A partir da pasta do projeto (`PROJETOS/002-monitoramento-de-imoveis/`):

```bash
python3 scripts/validar_imoveis.py --check
python3 -m unittest discover -s scripts -p "test_*.py" -v
```

Sem argumentos, valida o exemplo fictício em
[`../dados-exemplo/imoveis-exemplo.md`](../dados-exemplo/imoveis-exemplo.md)
com a configuração de exemplo [`config-exemplo.json`](config-exemplo.json).
Para o seu registro, copie a configuração para um arquivo seu, fora de
repositório público (teto e região são critério pessoal), ajuste categorias
e teto e aponte os caminhos:

```bash
python3 scripts/validar_imoveis.py --check --arquivo <seu-registro.md> --config <sua-config.json>
```

## O que tem aqui

- [`validar_imoveis.py`](validar_imoveis.py) — parse das linhas
  `- [CATEGORIA-NN]`, contagem por categoria, custo total e classificação
  (dentro do teto, acima do teto, a confirmar), id duplicado, link
  obrigatório e varredura de padrões que nunca entram em registro
  compartilhável (documento e telefone formatados).
- [`config-exemplo.json`](config-exemplo.json) — categorias, teto fictício
  e contagens esperadas do exemplo; `contagens_esperadas` é opcional e,
  quando presente, qualquer divergência reprova nomeando a categoria.
- [`test_validar_imoveis.py`](test_validar_imoveis.py) — 5 testes com dados
  fictícios, incluindo o caso central: soma conhecida baixa sem condomínio
  informado não vira "dentro do teto".

## Exemplo preenchido (fictício)

O registro de exemplo tem 6 anúncios inventados (3 aluguéis, 1 apartamento,
1 casa e 1 terreno para compra). Com o teto fictício de 1000 da
configuração de exemplo, a saída conferida é: 1 dentro do teto
(800 + 100 + 50 = 950), 4 acima do teto e 1 a confirmar, porque o
condomínio daquele anúncio não foi informado — mesmo com soma conhecida de
690, abaixo do teto. É esse "a confirmar" que separa custo de chute.

## Medição real agregada (uso de verdade, sem dado específico)

Este validador é a versão sanitizada e parametrizada do código que conferiu
a pesquisa real que originou o projeto. O que fica público é só o agregado
honesto, contado na fonte antes da sanitização. Bairro, preço individual,
link de anúncio e o teto pessoal da época não entram aqui nem em nenhum
arquivo deste projeto.

Pesquisa inicial medida: 05/12/2026, uma rodada completa.

| Indicador agregado | Contagem |
|---|---:|
| Aluguéis dentro do teto configurado na época | 8 |
| Apartamentos para compra registrados | 35 |
| Casas para compra registradas | 46 |
| Terrenos para compra registrados | 20 |
| Total de achados na rodada | 109 |

Conta que fecha: 8 + 35 + 46 + 20 = 109. Leitura honesta: é o retrato de
uma rodada, não uma série — sem rodadas seguintes registradas no mesmo
formato, não dá para afirmar tendência de preço, velocidade de saída do ar
nem "oportunidade" média, e nada disso é afirmado. O valor do número é
provar que houve medição real com validação de contagem, preço e link em
cada um dos 109 achados, não descrever o mercado de hoje.

## Como funciona por dentro (técnico)

- Parse por linha com expressão regular de id `[CATEGORIA-NN]` e campos
  nomeados (`preco`, `condominio`, `iptu`, `link`); valor ausente se
  escreve `nao informado` e vira `None`, nunca zero — zero é preço,
  ausência é outra coisa.
- Classificação só com os três valores presentes; faltou um, a situação é
  `a_confirmar` independentemente da soma conhecida.
- Contagens esperadas, quando configuradas, transformam a rodada em
  conferência fechada: achado apagado ou duplicado reprova na contagem,
  não passa despercebido.
- Configuração é JSON porque a biblioteca padrão lê JSON sem instalar
  parser de YAML; os placeholders de critério do método continuam em
  [`../CONFIG.example.yaml`](../CONFIG.example.yaml).

## Limites, com caso concreto

- **O script confere o registro, não o anúncio.** Preço pode ter mudado e
  imóvel pode ter saído do ar entre rodadas sem o validador saber;
  reverificar no portal continua sendo parte da rodada.
- **Custo total não é custo de morar.** Transporte, tempo de deslocamento e
  estado do imóvel não entram na soma; anúncio dentro do teto pode ser
  inviável por distância, e isso é julgamento seu, não do script.
- **Preço-isca passa no formato.** Anúncio com preço baixo demais e custo
  completo confere no validador; desconfiança de preço fora da curva é
  leitura humana registrada como observação, não regra automática.

## Privacidade

Seu teto, sua região detalhada e seu registro com links ficam fora de
repositório público. O que pode ser compartilhado é o método, o código e
agregado sem identificação, como a tabela acima. Regras completas em
[`../PRIVACIDADE.md`](../PRIVACIDADE.md). Exemplo que reprova: publicar a
lista com bairro, preço e link de cada achado junto do seu teto. Versão que
passa: publicar só "109 achados numa rodada, 8 aluguéis dentro do teto
configurado", sem dizer onde nem qual teto.
