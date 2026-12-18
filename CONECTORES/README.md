# Conectores — como documentar cada integração

Um conector é a ponte entre o agente de IA e um serviço externo: e-mail, planilha, repositório de código, notas, automação entre aplicativos. Esta pasta guarda uma ficha por conector, para qualquer pessoa saber, antes de ligar uma automação, o que aquela ponte realmente faz, o que ela não faz, que dado atravessa e como conferir se funcionou. Sem ficha, "conectado" vira boato: o agente afirma que leu, escreveu ou enviou sem ninguém saber por qual caminho.

## Como usar esta pasta

1. Antes de usar um serviço numa automação, abra a ficha dele aqui e confira capacidades verificadas, indisponíveis e limites.
2. Ao ligar o serviço na sua conta, preencha a sua cópia da ficha com os seus placeholders: `<conta>`, `<recurso>`, `<quem_autoriza>` e a data da sua verificação. Status de outra pessoa não vale para a sua conta.
3. Serviço novo sem ficha ganha ficha antes de entrar em fluxo: missão, capacidades, papel, dados, testes e falhas, no modelo abaixo.
4. Capacidade que ninguém verificou na conta real entra como "não verificada", nunca como promessa. Exemplo: uma ficha pode dizer "leitura de e-mail verificada em `<data>`; envio não verificado" — o fluxo que depende de envio espera a verificação ou usa outra rota declarada.

## Fonte única da verdade

Cada tipo de informação tem uma casa, e a ficha do conector declara qual é: código e documentação técnica no repositório (GitHub), arquivos no armazenamento de arquivos, gestão (projetos, tarefas, decisões) na ferramenta de notas, registros de execução em planilha, entrada de dados em formulário, visual em ferramenta de design, integrações sem conector direto em ferramenta de automação entre aplicativos e desenvolvimento em ambiente de código. Quando duas casas divergem, a fonte única vence e a outra é corrigida com leitura de volta — não se mantém duas verdades torcendo para coincidirem.

## Fichas desta pasta

| Conector | Arquivo | Papel típico |
|---|---|---|
| Gmail | [GMAIL.md](GMAIL.md) | Entrada de alertas e respostas; leitura e busca de e-mail |
| Google Sheets | [GOOGLE_SHEETS.md](GOOGLE_SHEETS.md) | Registro operacional em abas, com leitura de volta |
| Notion | [NOTION.md](NOTION.md) | Gestão: projetos, tarefas, decisões e incidentes |
| GitHub | [GITHUB.md](GITHUB.md) | Código e documentação técnica versionados |
| Zapier | [ZAPIER.md](ZAPIER.md) | Integrações e fluxos que rodam sozinhos ou sem conector direto |
| Indeed (via navegador) | [INDEED.md](INDEED.md) | Fonte de vagas lida pelo navegador, sem API afirmada |

Exemplo de ficha preenchida (fictício): uma confeitaria fictícia liga o e-mail de encomendas ao agente. A ficha dela registra missão "ler pedidos que chegam por e-mail", capacidade verificada "busca e leitura testadas em 2026-02-10 com 3 mensagens de teste", indisponível "envio em nome da loja não autorizado", dado que atravessa "nome e pedido do cliente, só no registro privado" e falha prevista "se a leitura falhar, nenhum pedido é inventado; o erro entra no registro e a dona é avisada". Com isso, qualquer pessoa que retome o fluxo sabe exatamente onde ele pode quebrar.

## Limites e privacidade

- Ficha não é credencial: senha, token e chave nunca entram nestes arquivos; ficam no cofre do ambiente e são usados pela via oficial de cada serviço.
- Identificador de conta, planilha, página ou repositório privado de alguém não entra em ficha pública: entra o placeholder `<identificador>` e a instrução de onde a pessoa encontra o dela.
- Status envelhece: "conectado" com data antiga é histórico, não garantia. Antes de depender de um conector, verifique na conta real e atualize a data da sua ficha.
- Nenhum conector é afirmado como usado sem verificação registrada com data e evidência.
