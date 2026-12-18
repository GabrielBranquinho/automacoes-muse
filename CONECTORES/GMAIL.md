# Conector: Gmail

## O que é e para que serve

O e-mail é a caixa de entrada onde alertas e respostas chegam sem o agente precisar vigiar cada site: alerta de vaga, resposta de recrutador, confirmação de pedido, aviso de vencimento. Como conector, o papel dele é entrada e leitura — buscar mensagens por remetente, assunto e data, ler o conteúdo completo das relevantes e transformar isso em registro. Enviar e-mail em nome de alguém é outra ação, com outra autorização, e não vem de graça com a leitura.

## Ficha modelo (preencha com os seus dados)

- Conta: `<conta_de_email>`; o que pode ser lido: `<remetentes_ou_assuntos_autorizados>`.
- Capacidades a verificar na sua conta: busca por termo e data; leitura do corpo completo e de anexos, se o fluxo precisar; contagem de mensagens por critério.
- Indisponível até prova contrária: enviar, responder, apagar, arquivar em massa e qualquer ação em site de terceiros a partir do e-mail.
- Papel na fonte única: entrada de alertas e respostas. O registro canônico do que foi decidido fica no ledger, na planilha ou na ferramenta de gestão — não na caixa de entrada.

## Exemplo preenchido (fictício)

Uma papelaria fictícia recebe encomendas e respostas de fornecedor por e-mail. A ficha dela autoriza leitura só de mensagens com o assunto contendo "encomenda" ou vindas de dois fornecedores nomeados na configuração privada. A cada ciclo, o agente busca mensagens novas desde o último registro, lê as que casam com o critério, anota pedido, prazo e remetente no registro da loja e avisa a dona só do que é novo. Mensagem fora do critério não é aberta; resposta a cliente continua sendo escrita e enviada pela dona.

## Mecanismo e limites

- Alerta não é a fonte: e-mail de alerta resume e pode atrasar, duplicar ou omitir. Caso concreto: um alerta de vaga pode chegar horas depois do anúncio e sem a descrição completa; a decisão se toma lendo o anúncio inteiro na fonte, e o e-mail serve de gatilho e de prova de chegada.
- Busca tem teto e critério: resultado cortado por limite da ferramenta não é "não há mais nada". A ficha registra o critério usado e, quando a contagem importa, confere por outra busca com janela menor.
- Caixa de entrada mistura vida pessoal e trabalho: leitura autorizada é por remetente e assunto declarados, não varredura geral. O que foi lido por engano não vira registro nem resumo para terceiros.
- Falha de leitura não inventa conteúdo: se a busca falhar, o ciclo registra o erro e nenhuma mensagem é presumida.

## Segurança e testes

- Senha só no cofre; o agente usa a conexão autorizada do ambiente, nunca pede senha em conversa.
- Teste mínimo ao ligar: enviar para si uma mensagem de teste com o assunto combinado, buscar pelo critério da ficha, ler o corpo e registrar data e resultado.
- Antes de qualquer envio em nome do dono: aprovação específica do texto e do destinatário exatos, registrada. Leitura autorizada não autoriza envio.

## Erros comuns

- Ler a caixa inteira porque o critério deu trabalho de definir: leitura ampla sem autorização declarada é invasão de privacidade, mesmo com boa intenção.
- Tratar alerta como decisão: o e-mail avisa que algo chegou; a decisão se toma na fonte completa.
