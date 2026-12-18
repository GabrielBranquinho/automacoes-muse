# Guias — como implementar, usar e consertar

Esta pasta reúne os guias de operação do repositório: como uma automação nova nasce com ficha e autorização, como usar o que já existe, como reproduzir localmente a parte executável e o que fazer quando algo quebra. Projeto específico mora em `PROJETOS/`; aqui fica o procedimento comum a todos, para ninguém reinventar o caminho a cada automação.

## Qual guia para qual momento

| Momento | Guia | O que você sai sabendo |
|---|---|---|
| Vou criar uma automação nova | [COMO_IMPLEMENTAR.md](COMO_IMPLEMENTAR.md) | Ficha, autorização, teste com dado fictício e registro |
| Vou usar uma automação existente | [COMO_UTILIZAR.md](COMO_UTILIZAR.md) | Onde está a instrução, como adaptar e o que aprovar |
| Quero conferir os números sem conta nenhuma | [COMO_REPRODUZIR_TRIAGEM.md](COMO_REPRODUZIR_TRIAGEM.md) | Como rodar a pontuação e o dashboard locais em modo de conferência |
| Algo falhou | [SOLUÇÃO_DE_PROBLEMAS.md](SOLUÇÃO_DE_PROBLEMAS.md) | Diagnóstico por sintoma, parada segura e registro do incidente |

Exemplo de uso preenchido (fictício): uma pessoa quer automatizar o aviso de encomendas da loja dela. Ela começa pelo guia de implementação, preenche a ficha com objetivo, gatilho, conectores e critério de aceite, combina quando o resumo chega e só então liga o fluxo com dados de teste. Na primeira falha — o conector de e-mail fora do ar — ela segue o guia de solução de problemas: registra o incidente, pausa a parte que depende do e-mail e mantém o restante rodando, em vez de desligar tudo ou fingir que o aviso saiu.

## Regras que valem nos quatro guias

- Autorização vem antes da ação externa: gastar, publicar, enviar em nome de alguém e apagar exigem aprovação específica do dono, registrada.
- Teste usa dado fictício declarado; resultado real só se afirma com evidência relida na fonte.
- Falha é registrada com o erro exato e o estado real conferido antes de repetir qualquer passo.
- Guia desatualizado é defeito: quando o procedimento muda, o guia muda no mesmo ciclo, com a data da alteração no [CHANGELOG.md](../CHANGELOG.md).
