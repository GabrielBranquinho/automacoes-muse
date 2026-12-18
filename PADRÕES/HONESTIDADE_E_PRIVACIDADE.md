# Honestidade e privacidade — padrões

Este arquivo é a regra de conduta do repositório: o que pode ser afirmado, com que evidência, e o que nunca entra em arquivo público. Ele existe porque automação com agente produz texto confiante com facilidade — e confiança sem evidência é o defeito que este padrão reprova antes de qualquer outro.

## Honestidade

- Todo fato tem estado declarado: proposto, configurado, executado, verificado, bloqueado ou não verificável. Estado não se promove por otimismo: executado vira verificado só com conferência na fonte.
- Separar fato, cálculo, estimativa, hipótese e recomendação, cada um nomeado como o que é. Estimativa com método declarado é honesta; estimativa vestida de fato é invenção.
- Nunca declarar executado, testado ou compatível o que não foi verificado. Roteiro de teste não é resultado de teste, e amostra pequena declara o tamanho: 1 envio não sustenta taxa, previsão nem afirmação de causa.
- Sem dado, o campo registra "não informado" ou "não verificado" — nenhuma estatística é inventada para preencher lacuna, ausência não vira zero e correlação não vira causalidade.
- Nota, quando existir, mede aderência ao critério configurado, não probabilidade de resultado no mundo. Decisão importante por portão binário não se disfarça de nota precisa.
- Número publicado se confere na fonte antes de afirmar, com denominador e janela. Quem executa não verifica o próprio trabalho antes de declarar pronto: verificação independente por leitura de volta é parte do padrão, não cortesia.
- Erro encontrado se corrige com registro do que estava errado e do que mudou, sem apagar o histórico do engano quando ele já foi publicado.

Exemplo preenchido (fictício): um relatório fictício de monitoramento diz "12 anúncios novos na semana, conferidos na página de cada um em 2026-02-10; 3 sem preço informado, registrados como não informado; variação de preço dos demais é cálculo sobre os 9 com preço, não fato de mercado". Cada número tem fonte, janela e denominador, e o que falta aparece como falta.

## Privacidade

Arquivo público deste repositório pode conter método, exemplo fictício declarado, configuração com placeholders e resultado agregado sem identificar ninguém. Não pode conter: nome completo de pessoa, telefone, CPF ou documento, data de nascimento, endereço completo, currículo ou documento pessoal, credencial de qualquer tipo, identificador de conta ou recurso privado, e biografia disfarçada de exemplo — formação, emprego, região, restrição e trajetória de uma pessoa real identificam tanto quanto o nome.

- Permitido não é obrigação de publicar: item que poderia entrar só entra se a documentação precisar dele.
- Campo não previsto é bloqueio até esclarecer: na dúvida sobre um dado, ele fica fora e a pergunta vai ao dono.
- Senha, token e chave nunca vão para arquivo, conversa ou memória; ficam só no cofre do ambiente e são usados pela via oficial de cada serviço.
- Exemplo é sempre fictício e declarado, de outra área e outra trajetória quando envolve pessoa, para ensinar o método sem expor ninguém.
- Antes de publicar, varredura por tipo de dado (nome, local, documento, conta, biografia) e leitura de volta do arquivo publicado.

## Se algo vazar

1. Corrigir o arquivo imediatamente e registrar a correção sem repetir o dado vazado.
2. Declarar o limite: commit antigo e cópia já baixada continuam existindo; correção de arquivo não apaga histórico nem cópia de terceiro.
3. Decisão sobre reescrever histórico é do dono, expressa e registrada, porque é operação destrutiva sobre o registro de todos.
4. A causa entra no registro de incidente e a varredura que falhou é ampliada, para o mesmo tipo de dado não passar de novo.

## Limites deste padrão

- Padrão de honestidade não garante verdade: garante que afirmação sem evidência aparece como o que é, para o leitor decidir com o estado real na frente.
- Privacidade aqui protege arquivo público; registro privado de quem opera segue a regra da conta e do serviço de cada um, declarada na ficha do projeto.
