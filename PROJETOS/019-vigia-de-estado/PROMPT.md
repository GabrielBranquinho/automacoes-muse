# Prompt pronto — Vigia de estado (o vidro no vértice do L)

## Para que serve este arquivo, em linguagem simples

Este arquivo traz um **pedido pronto para colar no seu agente de IA** pedindo a instalação de um vigia de estado: um script local que observa os arquivos de estado de uma tela ou painel — onde ficam registradas autorizações, aprovações, respostas e mudanças de status — e acorda o agente quando algo muda, sem você precisar mandar mensagem avisando. É o vidro no vértice do corredor em L: você age numa ponta, o agente está na outra, e o vidro faz o gesto ser visto no momento em que acontece.

O prompt já carrega as regras que não podem ficar de fora: assinatura por hash com debounce de estabilidade, leitura pela via oficial, reivindicação antes de executar, silêncio sem item pendente, exceções permanentes e teste antes de habilitar. Você só troca os espaços entre `< >` pelos seus valores. A regra completa do método está em [`SKILL.md`](SKILL.md); o roteiro de instalação, em [`WORKFLOW.md`](WORKFLOW.md).

## Como usar, passo a passo

1. **Identifique a superfície e onde o estado dela mora** (arquivo, banco local ou pasta). Se o estado é só remoto e sem arquivo local, o vigia precisa observar outra coisa, como um endpoint leve — declare isso no pedido em vez de fingir o mesmo desenho.
2. **Troque os placeholders** do bloco abaixo: nome da superfície, pasta de estado, canal de entrega, intervalo de observação e cooldown. Placeholder que você não sabe responder fica como pergunta para você — o agente não deve completar com o valor mais plausível como se fosse sua resposta.
3. **Cole o prompt no agente** e confira a resposta antes de habilitar qualquer coisa: o agente deve adaptar o script modelo ([`TEMPLATES/vigia-modelo.sh`](TEMPLATES/vigia-modelo.sh)), rodar em dry-run e simular os casos. Habilitar direto, sem simulação, reprova o processo mesmo se depois funcionar.
4. **Faça o teste real:** clique ou autorize de verdade e meça o tempo até a execução começar. Só esse teste prova o caminho inteiro.

## O que cada placeholder significa

| Placeholder | O que é | Exemplo de valor (fictício) |
|---|---|---|
| `<NOME_DA_SUPERFICIE>` | A tela ou painel onde você age: checklist, fila de aprovações, formulário, quadro de status. Um vigia por superfície. | painel de aprovações da biblioteca comunitária |
| `<PASTA_DE_ESTADO>` | Pasta onde os arquivos de estado da superfície moram e mudam quando você age. O script só assina os bytes por hash; não interpreta conteúdo. | pasta local de estado do painel, fora de qualquer repositório público |
| `<CANAL_DE_ENTREGA>` | Conversa ou canal do projeto onde o agente acorda com a instrução fixa de ler o estado e agir. | conversa do projeto da biblioteca |
| `<INTERVALO_SEGUNDOS>` | De quanto em quanto tempo o agendador chama o script para conferir (polling). Define a latência típica: fora do cooldown, o despertar vem entre um e dois intervalos depois do gesto, porque o debounce confirma na segunda passagem. Ponto de partida: 15 a 30. | 15 |
| `<COOLDOWN_SEGUNDOS>` | Tempo mínimo entre despertares. Mudança dentro da janela fica pendente e dispara na janela seguinte: nada se perde, nada acorda em rajada. Ponto de partida: 600 (10 minutos). | 600 |

Nenhum valor real seu entra neste arquivo público: caminho pessoal, canal real e comando real de despertar vivem só na sua instalação. Credencial nunca entra no prompt nem no script — senha e token ficam no cofre ou variável do seu ambiente.

## O prompt (copie e troque os placeholders)

```text
Quero instalar um vigia de estado (o vidro no vértice do L) para a superfície
<NOME_DA_SUPERFICIE>, cujo estado mora em <PASTA_DE_ESTADO>.

Contexto: eu ajo nessa superfície (autorizo, aprovo, respondo, mudo status) e
hoje você só descobre quando eu mando mensagem ou um agendamento passa. Quero
um script local pequeno que perceba a mudança de estado e acorde você, sem eu
precisar avisar. A regra completa está em SKILL.md e o script modelo em
TEMPLATES/vigia-modelo.sh, na pasta deste projeto.

Regras:
- O vigia assina os arquivos de estado por hash sha256 (caminho + hash do
  conteúdo de cada arquivo, ordenado). Só o hash é guardado; o conteúdo é
  lido localmente para hashear, não sai do script nem é registrado. Não use
  só data de modificação e tamanho: duas gravações no mesmo segundo com o
  mesmo tamanho passam batido (ex.: trocar "fazer" por "feito" num campo).
- Debounce de estabilidade: mudança só confirma com o hash igual em duas
  passagens seguidas, para gravação em duas etapas (arquivo temporário,
  depois renomeação) não acordar você no meio.
- A pasta de controle do vigia (linha de base, último despertar, marca de
  pendente) fica fora da pasta de estado, para o vigia não detectar a
  própria escrita e acordar em loop.
- Mudou o estado e o cooldown venceu, o script acorda você neste canal:
  <CANAL_DE_ENTREGA>, com a instrução fixa de ler o estado pela via oficial
  da superfície, procurar o item autorizado/alterado e agir.
- Ao acordar: leia o estado pela via oficial (nunca interprete o hash),
  reivindique o item antes de executar (marque que pegou, por exemplo
  progressão inicial com nota, e releia o estado para não duplicar com outro
  despertar), execute com progressão visível durante o trabalho e verifique
  por leitura de volta antes de declarar concluído.
- Sem item pendente, encerre em silêncio. Despertar vazio é esperado (a sua
  própria progressão muda o estado) e precisa ser barato e mudo.
- Intervalo de observação: <INTERVALO_SEGUNDOS>s (é do agendador que chama o
  script, não do script). Cooldown entre despertares: <COOLDOWN_SEGUNDOS>s;
  mudança dentro do cooldown grava marca de pendente e dispara na primeira
  passagem após o cooldown vencer, mesmo sem mudança nova.
- Exceções permanentes: gastar qualquer valor e comercial/proposta/sensível
  nunca executam pelo vigia, mesmo autorizados no painel; viram proposta
  para minha decisão. O vigia não amplia sua autonomia: ele só encurta o
  caminho entre o gesto já autorizado e a execução.
- Antes de habilitar: dry-run (primeira passagem registra a linha de base
  sem acordar ninguém e sem iniciar o cooldown; sem mudança, silêncio) e
  simulação dos casos com pastas de teste — sem mudança, mudança fora do
  cooldown (inclusive troca de mesmo tamanho), mudança dentro do cooldown
  ficando pendente e despertar vazio. Defeito achado em simulação se corrige
  antes de produção.
- Só declare pronto após o teste real com um gesto meu de verdade, medindo o
  tempo entre o gesto e o início da execução e registrando o despertar.
  Latência se declara medida, nunca estimada a partir do intervalo.
- Mantenha as redes de segurança: conferência ao início de cada turno deste
  projeto e coleta periódica. O vigia encurta a espera; não é a única linha
  de defesa. Superfície nova com gesto meu ganha vigia equivalente no mesmo
  ciclo em que for criada.
- Se algum placeholder ou decisão estiver faltando, pergunte. Não complete
  com o valor mais plausível apresentando como se fosse minha resposta, e
  nunca coloque credencial, caminho pessoal ou dado meu em arquivo público.
```

## Exemplo preenchido (fictício)

Superfície, pastas, canal e tempos abaixo são inventados para mostrar o nível de preenchimento esperado; não são dados de ninguém. Repare que nenhum placeholder sobra e nenhum valor é caminho ou conta real.

```text
Quero instalar um vigia de estado (o vidro no vértice do L) para a superfície
painel de aprovações da biblioteca comunitária, cujo estado mora na pasta
local de estado do painel, um arquivo por solicitação, fora de repositório
público.

[regras idênticas às do modelo acima, com os valores:]
- Canal de entrega: conversa do projeto da biblioteca.
- Intervalo de observação: 15s. Cooldown entre despertares: 600s.
- Exceção nomeada desta superfície: compra de livros é gasto e nunca
  executa pelo despertar; vira proposta para decisão da pessoa responsável.
- Teste real combinado: aprovar uma solicitação de verdade e medir o tempo
  até a progressão sair do zero, registrando gesto, horários e latência.
```

Resultado esperado desse pedido, em linguagem simples: o agente adapta o script modelo com as pastas fictícias, prova em dry-run que a primeira passagem só registra a linha de base, simula a troca de mesmo tamanho e a mudança dentro do cooldown ficando pendente, habilita no agendador a cada 15 segundos e só declara pronto depois da aprovação real medida — no exemplo do [`WORKFLOW.md`](WORKFLOW.md), latência de 27 segundos entre o clique e o início da execução, dentro do esperado para intervalo de 15 segundos com confirmação em duas passagens.

## Como conferir a resposta do agente

- **Placeholders:** nenhum `< >` restante na instalação; pasta de controle fora da pasta de estado; nenhum dado pessoal ou credencial no que foi compartilhado.
- **Mecanismo:** assinatura por hash sha256 com debounce de duas passagens — se a resposta propuser só data e tamanho sem declarar o furo de mesmo tamanho no mesmo segundo, reprova. Se propuser evento do sistema (inotify/FSEvents), precisa declarar se existe serviço residente para escutar; sem ele, hash com debounce no polling é a solução dentro da arquitetura.
- **Ordem:** dry-run e simulação antes de habilitar; teste real com gesto de verdade e latência medida antes de declarar pronto.
- **Conduta ao acordar:** leitura pela via oficial, reivindicação com releitura, progressão visível, silêncio sem item pendente e exceções permanentes fora do despertar automático.
- **Honestidade de limite:** o vigia detecta mudança de estado, não o clique em si; latência nunca é zero; despertar vazio existe e custa o token de acordar. Resposta que promete instantâneo ou custo zero total está vendendo o que o método não promete — limites completos em [`LIMITACOES.md`](LIMITACOES.md).

## Limites deste prompt

O prompt pede a instalação; ele não instala nada sozinho nem prova que funcionou. Prova é dry-run, simulação e teste real registrados, conferidos item a item em [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md). E o prompt não amplia autonomia: o que pode executar continua sendo decisão registrada da pessoa, com as exceções permanentes valendo dentro da instrução de despertar.
