# Modelos — fichas, prompts e testes reutilizáveis

Modelo é o esqueleto que impede esquecimento: os campos que toda automação precisa declarar antes de existir, o formato do prompt que outra pessoa cola no agente dela e a tabela onde teste vira evidência. Esta pasta guarda três modelos, cada um com instrução de uso, exemplo preenchido fictício e limite declarado. Modelo não é burocracia: campo vazio com motivo escrito é decisão; campo ausente é buraco que aparece na primeira falha.

## Os três modelos

| Modelo | Arquivo | Quando usar |
|---|---|---|
| Ficha completa de automação | [MODELO_AUTOMAÇÃO.md](MODELO_AUTOMAÇÃO.md) | Ao propor ou implementar qualquer automação nova |
| Prompt reproduzível | [MODELO_PROMPT.md](MODELO_PROMPT.md) | Ao publicar o passo "cole isto no seu agente" de um projeto |
| Testes mínimos | [MODELO_TESTES.md](MODELO_TESTES.md) | Antes de declarar qualquer fluxo pronto |

## Como usar

1. Copie o modelo para o lugar do projeto novo; nunca preencha o modelo nesta pasta.
2. Troque cada placeholder `<...>` pelo dado real ou declare "não se aplica" com o motivo ao lado.
3. Exemplo preenchido dentro do modelo é fictício e declarado: ele mostra o formato, não fornece valor para herdar.
4. Modelo preenchido se confere contra a realidade no primeiro teste: campo que a execução contradiz se corrige na ficha, com data.

Exemplo de escolha preenchido (fictício): uma pessoa vai automatizar o lembrete de contas da casa dela. Ela começa pela ficha, porque ainda não sabe quais conectores entram; com a ficha pronta e o fluxo testado, escreve o prompt reproduzível para a irmã usar o mesmo método na casa dela; e registra os testes na tabela antes de deixar o lembrete rodando sozinho. Inverter a ordem — prompt primeiro, ficha depois — publicaria instrução de um fluxo que ninguém provou.

## Limites

- Modelo garante pergunta feita, não resposta certa: ficha completa com critério errado continua errada, só que agora o erro está visível e corrigível.
- Nenhum modelo é afirmado sem existir nesta pasta, e modelo novo só entra com exemplo preenchido e limite declarado, no mesmo padrão dos três atuais.
