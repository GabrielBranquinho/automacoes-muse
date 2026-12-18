# Prompt pronto — Vigia de estado

Cole no seu agente, trocando os placeholders:

```text
Quero instalar um vigia de estado (o vidro no vértice do L) para a superfície
<NOME_DA_SUPERFICIE>, cujo estado mora em <PASTA_DE_ESTADO>.

Regras:
- O vigia assina os arquivos de estado por hash sha256 (só o hash é guardado;
  o conteúdo não sai do script nem é registrado), com debounce de estabilidade:
  mudança só confirma com o hash igual em duas passagens seguidas.
- Mudou o estado, ele acorda você neste canal: <CANAL_DE_ENTREGA>.
- Ao acordar, leia o estado pela via oficial, procure item autorizado/alterado,
  reivindique antes de executar (marque que pegou e releia), execute com
  progressão visível e verifique por leitura de volta.
- Sem item pendente, encerre em silêncio.
- Intervalo de observação: <INTERVALO_SEGUNDOS>s. Cooldown entre despertares:
  <COOLDOWN_SEGUNDOS>s; mudança dentro do cooldown fica pendente.
- Exceções permanentes: gastar qualquer valor e comercial/proposta/sensível
  nunca executam pelo vigia; viram proposta para minha decisão.
- Antes de habilitar: dry-run e simulação dos casos (sem mudança, mudança no
  cooldown, mudança fora do cooldown). Só declare pronto após o teste real
  com um gesto meu, medindo o tempo até a execução começar.
```
