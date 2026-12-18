# Padrões — documentação, honestidade e privacidade

Padrão é a regra que vale para o repositório inteiro, para cada arquivo novo nascer do mesmo jeito sem depender de quem escreveu. Esta pasta guarda os padrões de escrita e de conduta: como documentar, como versionar, como apresentar e, principalmente, o que nunca se afirma sem evidência e o que nunca entra em arquivo público. O detalhamento de honestidade e privacidade mora em [HONESTIDADE_E_PRIVACIDADE.md](HONESTIDADE_E_PRIVACIDADE.md).

## Padrões de documentação

- **Dois registros em todo arquivo público:** linguagem fácil (o que é, para que serve, como usar, exemplo preenchido fictício declarado) e linguagem técnica (mecanismo, limites com caso concreto, evidência). Arquivo que só o técnico entende exclui quem está começando; arquivo que só simplifica esconde o limite de quem vai operar.
- **Genérico significa adaptável, nunca raso:** placeholders nomeados para qualquer pessoa trocar pelos dados dela, com exemplo preenchido mostrando o formato. Resumir até sumir a explicação não é generalizar, é omitir.
- **Português brasileiro**, linguagem técnica, concisa e profissional, com termo explicado na primeira vez que aparece.
- **Número sempre com denominador, janela e fonte:** contagem sem dizer de quê, em que período e conferida onde não entra em vitrine.
- **Link interno válido:** caminho citado existe na árvore; link quebrado é defeito de publicação, não detalhe.

## Versionamento e commits

- Versionamento semântico: MAJOR para mudança incompatível, MINOR para funcionalidade nova, PATCH para correção.
- Commit descreve o que mudou e por quê, em linguagem que outra pessoa entende sem abrir o diff; histórico é registro, não rascunho.
- Versão não lançada se declara não lançada: sem tag e sem release, o documento diz isso em vez de fingir lançamento.

## Identidade visual

- Estética tecnológica, minimalista e profissional; paleta sóbria; tipografia legível.
- Contraste mínimo de 4,5:1 para texto normal, conferido no artefato final renderizado, não na intenção do desenho.
- Peça visual se confere no tamanho real de uso: miniatura ilegível reprova mesmo com arquivo bonito em tela cheia.

## Exemplo de aplicação (fictício)

Uma pessoa fictícia vai publicar o método dela de organizar receitas. Pelo padrão, o arquivo abre explicando em linguagem simples o problema e o uso, traz um exemplo preenchido com receitas inventadas e declaradas, depois detalha o mecanismo de classificação, os limites com caso concreto (receita sem tempo de preparo entra como "não informado", nunca com tempo chutado) e fecha com privacidade: foto e nome de quem enviou receita não entram sem autorização. Um leitor leigo entende o uso; um leitor técnico enxerga mecanismo e limite; nenhum dos dois encontra dado pessoal disfarçado de exemplo.

## Limites do padrão

- Padrão não substitui julgamento: arquivo que cumpre todos os itens e continua confuso está errado do mesmo jeito, e a verificação independente existe para pegar isso.
- Exceção a padrão se declara no arquivo, com motivo e data; exceção silenciosa vira regra nova sem ninguém decidir.
