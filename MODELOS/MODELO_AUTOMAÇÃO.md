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

- ID: EX-01. Nome: Lembrete de encomendas da papelaria. Descrição: avisa a dona quando uma encomenda passa de 2 dias sem retirada. Problema: encomenda esquecida na prateleira vira retrabalho e cliente irritado. Objetivo: nenhuma encomenda acima de 2 dias sem aviso registrado. Gatilho: todo dia às 9h. Condição: só avisa se houver encomenda vencida; sem vencida, silêncio. Ações: ler a planilha de encomendas e enviar aviso interno à dona; nenhum contato com cliente. Dependências: planilha e e-mail interno. Permissões: leitura da planilha, envio interno autorizado. Testes: 3 cenários com dado fictício em 2026-02-10, incluindo planilha vazia e data em formato trocado. Limitação: se a planilha não for atualizada na retirada, o aviso cobra encomenda já entregue — a ficha declara que a fonte é a planilha e quem a mantém é a equipe. Status: testada. Versão: 1.0.0.

## Como conferir a ficha

1. Cada campo tem resposta, `<a_definir>` com dono da pergunta, ou "não se aplica" com motivo.
2. Ação externa aparece nomeada com quem aprova; "o fluxo envia" sem aprovador reprova a ficha.
3. Limitação tem caso concreto, não frase genérica: o que acontece, em que situação, e qual é a rede de segurança.
4. Status só sobe com evidência: testada exige teste registrado; validada exige teste aprovado e confirmação do responsável.

## Mecanismo por trás da ficha (técnico)

A ficha funciona como contrato entre quem desenha, quem executa e quem confere. Gatilho e condições definem quando o fluxo pode acordar; ações e permissões definem o teto do que ele pode fazer acordado; variáveis separam método de dado pessoal, para a mesma ficha servir a outra pessoa trocando só os placeholders; testes e resultados ligam status a evidência, para "implementada" não ser opinião. Quando um campo muda na operação real — conector trocado, permissão ampliada, critério novo — a ficha muda no mesmo ciclo, com data no histórico, porque ficha desatualizada faz o próximo leitor operar um sistema que não existe mais.
