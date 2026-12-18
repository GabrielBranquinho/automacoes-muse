# Conector: Indeed (via navegador)

## O que é e para que serve

O Indeed é um portal de vagas: empresas publicam anúncios e quem procura trabalho lê, compara e se candidata. Neste repositório ele aparece como fonte de vagas acessada pelo navegador, com a sessão da própria pessoa — não há integração por API afirmada aqui. A distinção importa: leitura pelo navegador depende de página carregada, sessão válida e limites do próprio site, e qualquer afirmação sobre o que foi lido precisa vir da página lida por completo, não do título na lista.

## Ficha modelo (preencha com os seus dados)

- Acesso: navegador com a sua sessão; credencial só pelo cofre, digitada por você quando o site pedir.
- Buscas combinadas: `<funcoes>`, `<regiao>`, `<criterios_de_descarte>` e a ordem dos portais quando houver mais de um.
- Capacidades a verificar na sua conta: busca por termo e região; abertura do anúncio exato; leitura da descrição completa, requisitos e forma de candidatura.
- Indisponível até prova contrária: API oficial, envio automático sem leitura completa e qualquer contorno de bloqueio, captcha ou limite do site.

## Exemplo preenchido (fictício)

Uma pessoa fictícia em transição para atendimento ao cliente combina três buscas numa região fictícia, com piso salarial declarado na configuração dela. A cada ciclo, o agente lê cada anúncio por completo, aplica os portões combinados (função alinhada, requisitos reais atendidos, salário informado acima do piso ou não informado sem bloquear, local aceitável) e registra decisão e motivo por anúncio. Anúncio que não abre por bloqueio do site entra no registro como "bloqueado, não lido" e o ciclo segue nos outros portais: bloqueio de um portal não para o sistema nem vira candidatura fingida.

## Mecanismo e limites

- Lista de resultados não é leitura: título e resumo escondem requisito eliminatório. Caso concreto: um anúncio com título perfeito pode exigir registro profissional que a pessoa não tem, e isso só aparece no corpo do anúncio — decidir pelo título é decidir sem dado.
- Página pode mostrar só parte dos resultados, repetir anúncio patrocinado ou mudar a ordem entre ciclos. A defesa é deduplicar pelo identificador do anúncio e registrar o que foi efetivamente lido, com data.
- Sessão expira e site bloqueia automação: captcha, limite de acesso ou pedido de login são parada daquele portal, com registro do motivo, nunca tentativa de contorno.
- Candidatura é ação externa em nome da pessoa: só com critério cumprido, dados factuais conferidos e, quando houver questionário, respostas aprovadas por ela. Campo sem resposta conhecida vira pergunta, não invenção.

## Segurança e testes

- Senha nunca em arquivo nem em conversa; a sessão é da pessoa e o agente trabalha dentro do que ela autorizou.
- Teste mínimo ao ligar: uma busca combinada, abertura de um anúncio, leitura completa e registro da decisão com motivo, conferidos pela pessoa antes de qualquer candidatura real.
- Dado pessoal do currículo só entra nos campos que o portal pede, digitado conforme a regra combinada; documento e endereço completo quem digita é a própria pessoa.

## Erros comuns

- Decidir pelo título e pelo resumo da lista, sem abrir o anúncio completo.
- Repetir busca no portal bloqueado em vez de registrar o bloqueio e seguir nos outros.
