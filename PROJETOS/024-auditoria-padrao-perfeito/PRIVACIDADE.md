# PRIVACIDADE.md — O que nunca entra em arquivo público

Este arquivo declara a fronteira entre o método público da auditoria de padrão perfeito por lotes e a operação privada de quem a aplica: o que nunca entra em arquivo público, o que pode entrar, onde fica cada dado e quem vê, um exemplo fictício que reprova com a versão que passa ensinando o mesmo método, como conferir antes de publicar e o que fazer se vazar. Ele serve porque auditoria mexe exatamente com o material que não pode vazar — fila real com estado dos lotes, vereditos sobre arquivos reais, contagens reais, propostas ao dono e, no caminho, o dado pessoal que estava escondido num arquivo raso da coleção. A skill autossuficiente está em [`SKILL.md`](SKILL.md).

## O que nunca entra em arquivo público

- **Dado pessoal de qualquer pessoa:** nome completo ligado a documento, documento pessoal com dígito real ou fictício plausível — documento só aparece mascarado com X, na forma XXX.XXX.XXX-XX —, telefone, endereço, e-mail pessoal, data de nascimento e qualquer identificador que aponte para uma pessoa real.
- **Biografia disfarçada de exemplo:** trajetória real de alguém — formação, empregos, anos, restrições, valores — recontada como "exemplo fictício" sem nome. Exemplo que só trocou o nome continua sendo dado pessoal, e reprova na verificação mesmo sem nenhum identificador direto.
- **Operação real da sua auditoria:** fila real com estado dos lotes quando a coleção é sua, registro real de vereditos e reprovações, contagens reais de coleção privada, propostas ao dono, decisões pendentes e o conteúdo de exceção comercial ou sensível. Método é público; a sua fila, não.
- **Credencial e acesso:** senha, token ou chave de repositório, de CI ou de qualquer conta, em configuração, fila, registro, prompt ou exemplo. Credencial mora no cofre ou na variável de ambiente; em arquivo fica, no máximo, a referência a onde o segredo mora.
- **Caminho local e ambiente pessoal:** caminho absoluto da sua máquina, nome de pasta pessoal de trabalho e qualquer detalhe que revele a estrutura do seu ambiente em vez do método.
- **Conteúdo de arquivo da coleção que já era privado:** se a auditoria encontra dado pessoal num arquivo raso da coleção, a correção remove o dado e o registro anota o tipo do defeito sem reproduzir o dado. Registrar o vazamento com o dado dentro é vazar de novo, com data.

## O que pode entrar

- **O método completo:** diagnóstico contado na fonte e amostra com limite declarado, fila externa em lotes, um lote por vez no mesmo recurso, leitura inteira antes de reescrever, publicação com leitura de volta, verificador independente, correção só dos reprovados, CI conferida após cada lote, estado e contagens no mesmo ciclo, candidato novo já nascendo no padrão perfeito e exceções permanentes com proposta exata.
- **Placeholders e padrões seguros:** configuração de exemplo comentada só com placeholders, modelo de registro com campos definidos, checklist de pronto e roteiro de testes — a estrutura que outra pessoa adapta aos dados dela.
- **Exemplo fictício declarado, de outra área:** coleção, pessoas, datas e números inventados, com a conta fechando e a declaração de que são fictícios. Exemplo bom ensina o formato sem carregar a operação de ninguém.
- **Medição agregada pública quando a coleção é pública:** contagem de arquivos da coleção pública, entradas de arquivo único e estado que a própria vitrine já exibe. Agregado de coleção privada, não: denominador privado também é operação.
- **Tipo de defeito sem o conteúdo:** "exemplo com placeholder", "número que não fecha", "dado pessoal removido" — o tipo ensina e alimenta a conferência de script; o conteúdo removido não volta em nenhum arquivo.

## Onde fica cada dado

| Dado | Onde fica | Quem vê |
|---|---|---|
| Método, padrão perfeito de referência e fluxo | Arquivos públicos do projeto, como este | Qualquer pessoa |
| Configuração de exemplo com placeholders | `CONFIG.example.yaml` público | Qualquer pessoa |
| Configuração preenchida da sua coleção | Seu ambiente, fora de repositório público | Você, o agente que executa e o verificador |
| Fila externa real e estado dos lotes | Seu ambiente; pública só se a coleção e a fila forem públicas por decisão sua | Você e quem opera a auditoria com você |
| Registro real de diagnóstico, vereditos e correções | Seu ambiente, no mesmo regime da fila | Você, executor e verificador independente |
| Proposta de exceção e decisão pendente | Seu ambiente, registrada na fila | Você e quem você chamar para decidir |
| Credencial de repositório e de CI | Cofre ou variável de ambiente | Só o processo que precisa dela, nunca arquivo |
| Exemplo fictício declarado | Arquivos públicos do projeto | Qualquer pessoa |

A regra prática: se o dado descreve **como** auditar, pode ser público; se descreve **a sua** coleção, a sua fila, os seus vereditos ou uma pessoa real, fica no seu ambiente. Na dúvida entre método e operação, trate como operação.

## Exemplo que reprova e versão que passa (fictício)

**Reprova:** um registro de lote publicado num repositório público dizendo que a fila real da coleção de uma pessoa nomeada tem tantos arquivos aprovados, que o verificador reprovou o arquivo de currículos dela porque o exemplo trazia a formação, os anos de emprego e a pretensão salarial reais dela, e que a proposta pendente é apagar a pasta com os documentos dela, cujo número aparece mascarado só nos últimos dígitos. Reprova por quatro motivos: expõe operação real e estado da fila de uma coleção privada, reproduz biografia real como se fosse descrição de defeito, expõe decisão sensível pendente e mascara documento pela metade, o que continua sendo dado pessoal. Nenhum desses detalhes ensina o método melhor do que a versão limpa.

**Passa, ensinando o mesmo método:** o registro fictício da biblioteca de 8 guias de cozinha comunitária de uma associação inventada, denominador de 64 arquivos, em que o lote A teve 5 aprovados e 3 reprovados — placeholder em exemplo, número que não fecha e instrução para seção inexistente —, correção só dos 3 aprovada em nova verificação e fechamento em 8 de 8, com a pasta legada de 14 arquivos aguardando decisão nomeada fora do denominador. Associação, guias, datas e números são fictícios e declarados, a conta fecha em todas as linhas, nenhum dado pessoal aparece e documento, quando citado como padrão proibido, aparece só como máscara XXX.XXX.XXX-XX. Quem lê aprende fila, veredito, correção cirúrgica e exceção aguardando decisão sem saber nada da operação de ninguém.

## Como conferir antes de publicar

1. **Varredura por tipo, por script:** procurar nos arquivos novos os padrões proibidos — documento e telefone formatados, e-mail, caminho local absoluto, nome de pasta pessoal — e placeholders dentro de seção de exemplo. Script acha o mecânico; ausência de acerto não prova ausência de biografia disfarçada.
2. **Leitura de biografia disfarçada:** reler cada exemplo perguntando se ele poderia ser a trajetória real de alguém com o nome trocado — formação, anos, função, restrições e valores combinando com uma pessoa conhecida reprova, mesmo sem identificador.
3. **Fronteira método × operação:** conferir arquivo a arquivo se o conteúdo descreve como auditar ou descreve a sua coleção, fila, vereditos e propostas. Operação real sai do arquivo público e volta para o seu ambiente.
4. **Coerência do exemplo fictício:** contas fechando, datas coerentes, mesmo caso fictício em todos os arquivos e declaração de fictício presente onde o exemplo aparece.
5. **Leitura de volta do publicado:** depois de publicar, reler o que saiu arquivo a arquivo, conferindo que o público é exatamente o preparado conferido — arquivo certo na versão errada também vaza.

## Se vazar

Se dado pessoal, operação privada ou credencial aparecer em arquivo público, a ordem é: **remover ou substituir o conteúdo no mesmo ciclo**, sem esperar o próximo lote; **tratar credencial vazada como comprometida** e trocá-la na origem, porque apagar do arquivo não apaga cópia já baixada; **registrar o fato sem reproduzir o dado** — tipo do vazamento, onde estava, quando foi removido — para a conferência de script aprender o padrão; e **avisar o dono no mesmo ciclo**, com o que vazou em tipo e alcance, sem repetir o conteúdo. O limite precisa ser dito com todas as letras: histórico público de repositório e cópias já baixadas podem guardar o conteúdo removido, e reescrever histórico é exceção permanente que só acontece com decisão expressa do dono, ciente de que nem assim cópia de terceiro some. É por isso que a conferência antes de publicar é o portão de verdade: depois de publicado, a rede de segurança reduz dano, não desfaz exposição.
