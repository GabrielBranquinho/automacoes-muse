# Solução de problemas

Quando uma automação falha, a ordem importa: primeiro parar o dano, depois diagnosticar, só então repetir. Repetir às cegas é como uma falha simples vira duplicata, envio dobrado ou registro sobrescrito. Este guia organiza o diagnóstico por sintoma, com a parada segura e o registro que cada caso exige.

## Por sintoma

- **Conector indisponível ou erro de leitura.** Verifique o status do serviço e da conexão na conta real, registre o erro exato com data e hora e pause só a parte que depende dele. O restante do fluxo continua se não depender do dado que faltou. Nunca preencha o buraco com dado presumido: ausência registrada vale mais que número inventado.
- **Permissão negada.** Revise qual permissão foi pedida, por qual rota e com qual autorização registrada. Permissão negada não se contorna trocando de conta ou de ferramenta em silêncio: ou o dono concede pela via oficial, ou o fluxo muda de desenho com a limitação declarada na ficha do conector.
- **Execução duplicada.** Antes de reexecutar qualquer passo, confira o identificador único do evento e o registro do que já foi feito. Se a primeira tentativa pode ter funcionado, o estado real se confere na fonte — reler o registro, a planilha, a página — antes de repetir. Duplicata encontrada se corrige com registro da correção, não apagando o rastro.
- **Resultado divergente entre duas fontes.** A fonte única da verdade declarada na ficha vence; a outra é corrigida com leitura de volta. Divergência sem fonte única definida é defeito de desenho: defina a casa de cada dado antes de seguir operando.
- **Falha repetida.** Após três tentativas com a mesma falha, pause a automação, avise o responsável com o erro exato e o que ficou pendente, e só retome com causa identificada ou desenho alterado. Insistir no mesmo passo é gastar recurso para produzir o mesmo erro.

## Exemplo preenchido (fictício)

Uma papelaria fictícia percebe que o aviso de encomenda chegou duas vezes para a mesma cliente. A dona pausa o envio, confere o registro e encontra o mesmo identificador de pedido processado em dois ciclos porque a deduplicação olhava o e-mail da cliente, e ela tinha feito dois pedidos legítimos no mesmo dia. A correção troca a chave para o identificador do pedido, o incidente entra no registro com causa e correção, e o teste de reenvio do mesmo pedido prova que a segunda vez é segurada. Só então o envio volta.

## Registro de incidente

Todo incidente relevante vira registro com: data e hora, sintoma observado, erro exato quando houver, o que foi pausado, estado real conferido na fonte, causa identificada ou "causa não identificada" declarado, correção aplicada e teste que provou a correção. Incidente sem causa identificada não se fecha como resolvido: fecha como mitigado, com a vigilância combinada.

## Limites

- Este guia diagnostica procedimento, não conserta serviço de terceiro: queda de portal, mudança de página e limite de conta são do fornecedor, e o papel do sistema é registrar, pausar com segurança e declarar o que ficou sem fazer.
- Parada segura tem custo declarado: o que não rodou durante a pausa entra no resumo como pendente, nunca como feito.
