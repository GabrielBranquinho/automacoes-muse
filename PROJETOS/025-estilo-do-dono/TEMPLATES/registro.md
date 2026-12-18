# TEMPLATES/registro.md — Registro de corpus, traços, aprovações, correções e degraus

Modelo do registro externo do método: onde ficam o corpus fornecido pelo dono, a tabela de traços com evidência contada, cada texto com fatos verificados e veredito de aprovação, cada correção classificada e cada decisão de degrau de autonomia. É este registro que prova que o estilo veio do corpus, que o fato foi conferido antes da frase e que a autonomia foi conquistada por teste — não a sensação de que "está soando como ele". Registro real fica fora de arquivo público; o modelo público traz só placeholders e exemplo fictício declarado.

## O que registrar

- **Corpus:** quantidade de textos, tipos, período, total de palavras, média por texto e confirmação de autoria, com exceções não autorais marcadas.
- **Traços extraídos:** cada placeholder de estilo preenchido — tom, estrutura, aberturas, fechamentos, tamanho e ritmo, vocabulário, números, nunca fazer, não aprender — com numerador e denominador no corpus.
- **Skill aprovada:** data da aprovação do dono e correções de traço feitas antes do primeiro texto.
- **Cada texto:** tipo, destino, afirmações verificadas com fonte e veredito, varredura de confidencialidade, degrau vigente, aprovação ou amostragem, e correções classificadas.
- **Exceções encaminhadas:** caso comercial, de gasto ou sensível detectado, proposta exata preparada e decisão do dono, sem envio nem pagamento pelo agente.
- **Degraus:** critério de teste declarado antes, contagem da série, decisão do dono, tipo de texto liberado, amostragem combinada e condição de volta.

## Modelo de linha de ocorrência

```text
<data> · <tipo de ocorrência: corpus, traço, skill, texto, correção, exceção ou degrau> · <resumo em uma frase> · evidência: <contagem, fonte ou aprovação que sustenta> · estado: <aprovado, corrigido, removido, encaminhado ou pendente>
```

## Definição dos campos

- **Data:** dia da ocorrência, no formato ano-mês-dia. Registro sem data não prova ordem, e ordem importa: skill aprovada antes do primeiro texto, critério declarado antes do teste.
- **Tipo de ocorrência:** uma das sete classes acima. Correção sem classe — estilo, fato ou confidencialidade — não volta para o lugar certo e se repete.
- **Resumo:** o fato em uma frase, sem dado pessoal nem biografia. Nome de cliente, endereço e documento nunca entram; documento só como máscara X quando o formato precisa ser mencionado.
- **Evidência:** a contagem, a fonte conferida ou a aprovação que sustenta a linha. Traço sem numerador e denominador, fato sem fonte e degrau sem série contada são linhas incompletas.
- **Estado:** aprovado, corrigido, removido, encaminhado ao dono ou pendente. Pendente nomeado é estado honesto; pendente escondido vira autonomia sem dono.

## Exemplo preenchido (fictício)

Registro fictício da arquiteta paisagista autônoma fictícia Lia Prado, do corpus ao primeiro degrau liberado:

```text
2026-02-02 · corpus · 12 textos fornecidos pela dona: 8 posts curtos, 2 textos longos e 2 descrições de serviço, de setembro de 2025 a janeiro de 2026 · evidência: 4.860 palavras no total, média de 405 por texto, autoria confirmada por ela · estado: aprovado
2026-02-03 · traço · abertura com cena concreta do jardim · evidência: 10 de 12 textos do corpus · estado: aprovado
2026-02-03 · traço · estrutura problema, decisão, resultado, limite · evidência: 9 de 12 textos · estado: aprovado
2026-02-03 · traço · número com unidade e contexto · evidência: 11 de 12 textos · estado: aprovado
2026-02-03 · traço · fechamento com pergunta específica ao leitor · evidência: 7 de 12 textos · estado: aprovado
2026-02-03 · traço · superlativo sem prova nunca aparece · evidência: 0 de 12 textos, ausência confirmada pela dona como escolha · estado: aprovado
2026-02-03 · traço · termo técnico sem tradução marcado como deslize a não aprender · evidência: 1 de 12 textos, confirmado pela dona como pressa · estado: corrigido
2026-02-05 · skill · skill de estilo sanitizada aprovada pela dona antes do primeiro texto, sem dado pessoal nem biografia · evidência: aprovação registrada dela · estado: aprovado
2026-02-06 · texto · post curto sobre canto de sombra, degrau inicial · evidência: 3 afirmações conferidas no registro de obra, 2 confirmadas e 1 corrigida de 30 para 60 dias; varredura de confidencialidade sem ocorrência · estado: aprovado com correções
2026-02-06 · correção · promessa absoluta trocada por limite declarado e fechamento encurtado · evidência: 2 correções de estilo da dona, regra registrada na skill no mesmo dia · estado: corrigido
2026-02-20 · texto · série de teste fechada no degrau inicial · evidência: 10 textos aprovados um a um entre 2026-02-06 e 2026-02-20; correções de estilo 9 nos primeiros 5 e 1 nos últimos 5, total 10; últimas 4 aprovações sem correção de estilo; 23 afirmações verificadas, 2 corrigidas e 1 removida por falta de fonte · estado: aprovado
2026-02-21 · degrau · autonomia liberada só para post curto rotineiro, com registro de cada post e amostragem de 1 em cada 5 · evidência: critério declarado antes cumprido, 10 aprovados e últimas 4 aprovações sem correção de estilo; decisão registrada da dona · estado: aprovado
2026-02-24 · exceção · pedido de proposta e preço de condomínio fictício e sugestão de anúncio pago detectados · evidência: proposta exata de resposta e estimativa do anúncio preparadas no registro, sem envio nem gasto pelo agente · estado: encaminhado
```

Leitura do exemplo: o corpus fecha a conta dos tipos, 8 mais 2 mais 2 igual a 12, e a média fecha com o total, 4.860 dividido por 12 igual a 405. Cada traço carrega numerador e denominador, inclusive a ausência confirmada e o deslize marcado. A série de teste fecha nas correções, 9 mais 1 igual a 10, e nas afirmações, 23 verificadas com 2 corrigidas e 1 removida. O degrau liberado nomeia o tipo de texto e a amostragem, e a exceção aparece encaminhada, não respondida. Números fictícios; copie o formato da linha e das contas, não os valores.

## Regras do registro

- Registrar no mesmo ciclo em que a ocorrência acontece: correção registrada depois vira correção repetida antes.
- Nenhuma linha guarda dado pessoal, biografia, nome de cliente, endereço, contato ou documento com dígito; documento só como máscara X.
- Traço, fato e degrau sem evidência contada ou fonte nomeada são linhas incompletas e não sustentam decisão.
- Exceção encaminhada registra proposta exata e decisão do dono; resposta enviada pelo agente em caso de exceção é defeito grave do método, registrado como tal.
- Amostragem de degrau liberado entra no registro com veredito; defeito em amostragem pode devolver o tipo de texto ao degrau inicial, e a volta também é registrada.
- Reextração periódica do estilo, quando o dono fornecer corpus novo, entra como ocorrência nova sem apagar a tabela antiga: a mudança de voz fica visível.

## Como ler o registro depois de um mês

Um mês de registro responde três perguntas sem depender de memória. Primeira: o estilo está estável ou mudando? Comparar a tabela de traços vigente com correções de estilo recentes mostra traço que o dono abandonou e regra que precisa de reextração. Segunda: o fato está sendo conferido ou só declarado? Afirmações corrigidas e removidas sobre o total verificado mostram se a fonte é usada de verdade; zero correção por muito tempo pode significar fonte perfeita ou conferência frouxa, e a amostragem decide qual. Terceira: a autonomia continua merecida? Defeitos de amostragem classificados, exceções encaminhadas e qualquer caso respondido pelo agente mostram se o degrau se sustenta, precisa de amostragem maior ou deve voltar ao inicial. Registro que ninguém lê vira arquivo morto; leitura mensal curta, com decisão registrada, é o que mantém o método vivo depois da empolgação da instalação.
