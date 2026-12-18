# Modelo de automação — ficha completa

Copie esta ficha para o projeto novo e preencha cada campo. Campo sem resposta conhecida fica com `<a_definir>` e vira pergunta ao dono; campo que não se aplica recebe "não se aplica" com o motivo. Ficha completa é o que separa automação desenhada de improviso com agendamento: quem lê sabe o que dispara, o que pode quebrar, quem aprova e como desliga.

## Ficha (placeholders)

- ID: `<numero_ou_codigo>`
- Nome: `<nome_curto>`
- Descrição: `<uma_frase_do_que_faz>`
- Problema resolvido: `<dor_concreta_que_existe_hoje>`
- Objetivo: `<resultado_observavel>`
- Funcionamento: `<como_o_fluxo_trabalha_em_linguagem_simples>`
- Fluxo de execução: `<etapas_com_entrada_e_saida>`
- Gatilhos: `<evento_ou_agendamento_que_dispara>`
- Condições: `<quando_roda_e_quando_nao_roda>`
- Ações executadas: `<o_que_o_fluxo_faz_incluindo_acao_externa>`
- Variáveis e configuração: `<placeholders_e_onde_as_respostas_ficam>`
- Dependências: `<conectores_contas_e_servicos>`
- Permissões: `<minimo_necessario_e_quem_autoriza>`
- Requisitos de aparelho e sistema: `<aparelho_sistema_ou_nao_se_aplica>`
- Compatibilidade: `<onde_foi_testado_e_onde_nao_foi>`
- Implementação passo a passo: `<ordem_de_construcao>`
- Instruções de utilização: `<como_a_pessoa_usa_no_dia_a_dia>`
- Prompt original: `<instrucao_que_criou_ou_cria_o_fluxo>`
- Prompt reproduzível: `<mensagem_pronta_para_outra_pessoa_colar>`
- Testes realizados: `<cenarios_com_data_e_evidencia>`
- Resultados: `<o_que_foi_medido_com_denominador>`
- Limitações: `<o_que_nao_promete_com_caso_concreto>`
- Solução de problemas: `<sintomas_paradas_e_registro>`
- Segurança e privacidade: `<dado_que_atravessa_e_o_que_nunca_entra>`
- Histórico de alterações: `<data_e_o_que_mudou>`
- Status: `<planejada_desenvolvida_implementada_testada_validada_experimental_indisponivel_ou_descontinuada>`
- Versão: `<versao>`

## Exemplo preenchido (fictício)

A mesma ficha acima, preenchida campo a campo para uma papelaria fictícia — nenhum dado abaixo é de uma loja real:

- ID: EX-01
- Nome: Lembrete de encomendas da papelaria
- Descrição: avisa a dona quando uma encomenda passa de 2 dias sem retirada.
- Problema resolvido: encomenda esquecida na prateleira vira retrabalho e cliente irritado, e ninguém percebe até o cliente cobrar.
- Objetivo: nenhuma encomenda acima de 2 dias sem aviso registrado.
- Funcionamento: todo dia de manhã o fluxo lê a planilha de encomendas, separa as que passaram de 2 dias sem retirada e manda um aviso interno único à dona, com a lista; sem encomenda vencida, não manda nada.
- Fluxo de execução: (1) entrada — planilha de encomendas lida às 9h; (2) cálculo — dias desde a chegada de cada encomenda não retirada; (3) saída — aviso interno com as vencidas, ou silêncio registrado quando não há nenhuma; (4) registro — linha datada com quantas vencidas foram avisadas.
- Gatilhos: agendamento diário às 9h, nos dias em que a loja abre.
- Condições: só avisa se houver encomenda vencida; planilha inacessível pausa o ciclo e registra o erro, sem aviso inventado.
- Ações executadas: ler a planilha e enviar aviso interno à dona. Nenhum contato com cliente, nenhum gasto, nenhuma alteração na planilha.
- Variáveis e configuração: prazo de vencimento (2 dias), horário do aviso (9h) e endereço interno da dona ficam na configuração do fluxo, fora desta ficha pública; trocar a loja é trocar esses três valores.
- Dependências: planilha de encomendas mantida pela equipe e serviço de e-mail interno.
- Permissões: leitura da planilha e envio de e-mail interno, autorizados pela dona; sem permissão de escrita na planilha nem de contato com cliente.
- Requisitos de aparelho e sistema: não se aplica a aparelho próprio — o fluxo roda no serviço de agendamento da conta da loja; a dona só precisa ler e-mail.
- Compatibilidade: testado com a planilha e o e-mail interno desta loja fictícia; não testado com outro serviço de planilha nem com aviso por mensagem instantânea.
- Implementação passo a passo: (1) definir as colunas da planilha (encomenda, chegada, retirada); (2) montar a leitura e o cálculo de dias; (3) montar o aviso interno com a lista; (4) rodar os cenários de teste com dado fictício; (5) ligar o agendamento diário e registrar a primeira semana.
- Instruções de utilização: a equipe marca a retirada na planilha no ato da entrega; a dona lê o aviso das 9h e cobra a prateleira, não o cliente; encomenda avisada por engano é anulada no registro, com o motivo.
- Prompt original: "Monte um aviso diário das encomendas que passam de 2 dias sem retirada, a partir da nossa planilha, sem falar com cliente."
- Prompt reproduzível: "Anexei a ficha desta automação. Adapte prazo, horário e endereço interno aos meus dados, rode os cenários de teste com dado fictício antes de ligar o agendamento e registre cada ciclo, inclusive os sem encomenda vencida."
- Testes realizados: 6 cenários com dado fictício em 2026-02-10 — caminho normal, planilha vazia, ciclo duplicado no mesmo dia, permissão de envio negada, planilha inacessível e reversão de aviso gerado por engano — todos com resultado e evidência registrados.
- Resultados: na semana fictícia de observação, 14 avisos de encomenda vencida; 12 retiradas no dia seguinte ao aviso e 2 ainda na prateleira ao fim da semana (12 + 2 = 14). Número fictício, só para mostrar o formato com denominador.
- Limitações: se a planilha não for atualizada na retirada, o aviso cobra encomenda já entregue — a fonte é a planilha e quem a mantém é a equipe; o fluxo não enxerga a prateleira.
- Solução de problemas: aviso não chegou — conferir o registro do ciclo (silêncio por não haver vencida, erro de leitura ou recusa de envio aparecem nomeados); aviso repetido — a chave do dia segura o segundo ciclo; encomenda já entregue no aviso — anular no registro e corrigir a planilha na fonte.
- Segurança e privacidade: nome e telefone de cliente não entram no aviso nem nesta ficha; o aviso interno traz só o código da encomenda e os dias de espera, e a planilha completa fica na conta da loja.
- Histórico de alterações: 2026-02-10 — ficha criada e testada com dado fictício; nenhuma alteração depois disso neste exemplo.
- Status: testada (teste registrado; validada só após confirmação da dona em uso real).
- Versão: 1.0.0

## Como conferir a ficha

1. Cada campo tem resposta, `<a_definir>` com dono da pergunta, ou "não se aplica" com motivo.
2. Ação externa aparece nomeada com quem aprova; "o fluxo envia" sem aprovador reprova a ficha.
3. Limitação tem caso concreto, não frase genérica: o que acontece, em que situação, e qual é a rede de segurança.
4. Status só sobe com evidência: testada exige teste registrado; validada exige teste aprovado e confirmação do responsável.

## Mecanismo por trás da ficha (técnico)

A ficha funciona como contrato entre quem desenha, quem executa e quem confere. Gatilho e condições definem quando o fluxo pode acordar; ações e permissões definem o teto do que ele pode fazer acordado; variáveis separam método de dado pessoal, para a mesma ficha servir a outra pessoa trocando só os placeholders; testes e resultados ligam status a evidência, para "implementada" não ser opinião. Quando um campo muda na operação real — conector trocado, permissão ampliada, critério novo — a ficha muda no mesmo ciclo, com data no histórico, porque ficha desatualizada faz o próximo leitor operar um sistema que não existe mais.
