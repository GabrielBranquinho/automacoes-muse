# Conector: GitHub

## O que é e para que serve

O GitHub é a casa do código e da documentação técnica versionada: cada alteração vira um commit com autor, data e diferença visível, e qualquer pessoa pode ler o histórico e conferir o que mudou. Num sistema de automações com agente, ele é a fonte única da verdade para método e documento público sanitizado — o que está no repositório é o que vale; rascunho em conversa não vale até ser publicado e relido.

## Ficha modelo (preencha com os seus dados)

- Repositório: `<dono>/<repositorio>`, visibilidade `<publico_ou_privado>`, branch principal `<branch>`.
- Capacidades a verificar na sua conta: leitura de arquivos e histórico; escrita (commit) só nos caminhos autorizados; issues e discussões, se o fluxo usar; tags e releases, se houver lançamento.
- Papel na fonte única: código e docs. Registro operacional, dado pessoal e decisão comercial não moram aqui.
- Quem autoriza escrita: `<quem_autoriza>`; ação destrutiva ou reescrita de histórico nunca é automática.

## Exemplo preenchido (fictício)

Uma biblioteca comunitária fictícia publica o método dela num repositório público. A ficha registra: repositório `biblioteca-exemplo/metodos`, branch `main`, escrita autorizada só na pasta de documentos, leitura de volta após cada publicação conferindo o arquivo no commit novo, e regra de privacidade "nome de leitor, telefone e endereço nunca entram; exemplo é sempre fictício e declarado". Quando uma publicação falha no meio, o registro diz "não publicado" e o fluxo confere o estado real antes de tentar de novo, porque a primeira tentativa pode ter funcionado.

## Mecanismo e limites

- Commit é fotografia do conteúdo: corrigir um arquivo não apaga a versão antiga do histórico. Caso concreto: um dado pessoal publicado por engano continua visível em commits antigos mesmo depois da correção; remover do histórico é operação separada, destrutiva e só com decisão expressa do dono.
- Escrita por integração pode ter permissão menor que a da interface web: arquivo de workflow, por exemplo, pode ser recusado para a integração e exigir a interface. A ficha registra a rota que funcionou, com data, em vez de afirmar que "dá para escrever tudo".
- Leitura de volta é a evidência: depois de publicar, reler o arquivo no commit confirmado e comparar com o texto enviado. "Enviei" sem reler não prova conteúdo.
- Repositório público é vitrine: tudo que entra pode ser copiado por qualquer pessoa. Antes de publicar, varredura de dado pessoal e de biografia disfarçada de exemplo.

## Segurança e testes

- Credencial só pelo cofre e pela via oficial de autorização do serviço; nunca token colado em arquivo, conversa ou commit.
- Teste mínimo ao ligar: ler um arquivo conhecido, publicar uma alteração pequena autorizada, reler no commit novo e registrar data, commit e resultado na ficha.
- Falha de escrita: registrar o erro exato, conferir o estado real do repositório e só então decidir repetir — repetir sem conferir pode duplicar ou sobrescrever trabalho de outra pessoa.

## Erros comuns

- Publicar e não reler: o commit pode ter ido para outra branch ou com arquivo faltando, e só a leitura de volta mostra.
- Tratar repositório como registro operacional: número vivo de operação em arquivo versionado envelhece e polui o histórico; ele mora no registro próprio.
