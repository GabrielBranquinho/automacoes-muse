---
name: testar-pagina-chrome
description: Inspeção técnica de página com Chrome DevTools: console, rede e desempenho em perfil isolado, sem perfil pessoal.
---

# Testar Página no Chrome (skill individual do projeto agregador)

Arquivo autossuficiente: baixe este `.md`, coloque na sua IA e peça para executar. A IA deve fazer as perguntas de adaptação antes de começar e nunca presumir o ambiente de quem escreveu o arquivo. Genérico aqui significa **adaptável** por placeholders, nunca raso: o texto explica em linguagem simples o que inspecionar uma página significa e, em linguagem técnica, por que perfil isolado, evidência com URL e momento e separação entre fato e interpretação sustentam o relatório.

## Relação com a biblioteca de skills (projeto 008) — duplicidade declarada

Esta é a mesma ferramenta que vive na biblioteca de skills do projeto 008, em `PROJETOS/008-biblioteca-de-skills/SKILLS/testar_pagina_chrome/SKILL.md`, com o mesmo `name: testar-pagina-chrome` no frontmatter. A cópia aqui existe porque o projeto 017 é um agregador: a skill roteadora dele escolhe a ferramenta pelo tipo de saída e carrega a skill individual guardada ao lado dela, na pasta `skills/`. Quem baixar só o projeto 017 leva esta skill completa; quem baixar só a biblioteca leva a outra.

As duas versões têm de dizer a mesma coisa sobre método, portões e limites — perfil isolado e headless, sem estatísticas de uso e sem perfil pessoal, inspeção técnica de console, rede e desempenho, e navegador principal do agente para navegar e agir são a mesma regra nas duas. Se um dia divergirem, isso é defeito a corrigir no texto divergente, nunca escolher uma em silêncio e deixar a outra velha. Apagar ou renomear uma das cópias é decisão de quem mantém o repositório, não desta skill.

## O que é, em linguagem simples

É abrir uma página web num Chrome de laboratório — isolado, sem o seu perfil, sem suas contas logadas, sem janela visível (headless) — e ler o que acontece por dentro: erros no console (o registro de mensagens e erros que a página emite), requisições de rede (o que ela pede e recebe de servidores) e desempenho de carregamento.

Serve para responder "por que essa página quebra, demora ou não carrega?" com evidência medida, em vez de achismo. Não serve para navegar como usuário: login, formulário e compra são trabalho do navegador principal do seu ambiente, com a sua sessão e o seu controle.

## Quando usar

- Análise técnica de um site ou página: erros de console, requisições de rede, desempenho e estrutura renderizada.

## Quando não usar

- Para navegar e agir em sites como usuário (login, formulário, compra): para isso prefira o navegador principal do seu ambiente de IA.
- Com perfil pessoal do navegador: inspeção técnica roda isolada.

## Perguntas de adaptação (entrevista)

Antes de começar, a IA pergunta e registra as respostas na configuração abaixo:

1. Qual página testar e o que exatamente verificar (console, rede, desempenho, um erro específico)?
2. O Chrome DevTools MCP já está instalado no seu ambiente? Qual versão?
3. A página exige login? Se exigir, a inspeção isolada não terá a sessão; defina com o dono como proceder sem expor credencial.
4. Onde fica o registro da inspeção e o registro de uso, com URL, momento e evidências?
5. Quem aprova publicar o relatório nomeando o site, se for o caso?

## Configuração de exemplo (placeholders)

```yaml
inspecao:
  pagina_e_objetivo: "<URL e o que verificar: console, rede, desempenho, erro>"
  devtools_mcp: "<instalado e versao conferida no ambiente>"
  exige_login: "<nao | sim, e o procedimento combinado sem expor credencial>"
  onde_registro: "<arquivo ou pasta do relatorio da inspecao>"
  onde_registro_de_uso: "<arquivo ou espaco do registro de uso>"
  quem_aprova_publicar: "<quem aprova publicar relatorio nomeando o site>"
```

## Passo a passo

1. **Anuncie a ferramenta antes de começar** (regra comum do projeto agregador): diga ao dono que vai usar o Chrome DevTools MCP, em qual página e para verificar o quê.
2. **Rode isolado e headless.** Sempre sem perfil pessoal e sem coleta de estatísticas de uso ou de desempenho externo (flags equivalentes a `--isolated --headless --no-usage-statistics --no-performance-crux`). Isolado quer dizer perfil descartável: nada da sua navegação pessoal entra, nada da inspeção fica.
3. **Capture a evidência.** Mensagens de console, requisições relevantes e métricas, com a URL e o momento do teste. Evidência sem URL e sem horário não se reproduz depois.
4. **Separe fato de interpretação.** Fato medido é o que a ferramenta leu; interpretação é a sua explicação do porquê. Página que não carregou ou exigiu login é reportada como não verificada, não como aprovada.
5. **Confira o artefato final** — o relatório entregue, com fato, interpretação e não verificado separados — e entregue com estado declarado. Nada publicado nomeando site de terceiros sem aprovação específica.

## Mecanismo técnico

O Chrome DevTools MCP expõe para a IA as mesmas ferramentas de inspeção que um desenvolvedor usa no navegador: console, rede, elementos renderizados e métricas de desempenho. Como a inspeção roda num perfil isolado e descartável, o resultado é o da página "fria": sem cache da sua navegação, sem extensões, sem sessão logada. Isso é uma virtude para medir carregamento e erro reproduzível, e um limite para qualquer coisa que dependa de conta: página atrás de login mostra a tela de login, não o conteúdo.

Desempenho medido headless também é retrato de laboratório: máquina, rede e ausência de extensões diferem do celular do visitante real. O número vale para comparar antes e depois de uma correção no mesmo ambiente, não como promessa do que cada visitante sente. E requisição de rede pode carregar dado sensível em endereço e cabeçalho: o registro guarda o necessário para diagnosticar, sem reproduzir token ou dado pessoal que a página tenha trafegado.

## Portões de aprovação

- Testar página que exige credencial ou dado pessoal: só com decisão do dono e sem registrar segredo.
- Publicar o relatório nomeando o site de terceiros: decisão do dono, com fato e interpretação separados.

## Exemplo preenchido (fictício, completo)

Situação fictícia: a página de agendamento de uma clínica veterinária fictícia, "Clínica Pata Feliz", demora para mostrar os horários livres; o dono pede inspeção técnica da página pública, sem login. Endereço fictício do exemplo: https://example.com/pata-feliz/agendamento

- **Anúncio:** "Vou inspecionar a página de agendamento no Chrome isolado para ler console, rede e desempenho."
- **Execução:** Chrome DevTools MCP em modo isolado e headless, perfil descartável, sem coleta de estatísticas; URL e momento do teste registrados.
- **Fato medido:** a página carregou o cabeçalho e o formulário, mas a lista de horários ficou em "carregando" por cerca de 5,6s até aparecer; o console registrou um aviso de script lento ao montar a lista; a requisição que busca os horários respondeu com erro do servidor (código 503) em 1 das 3 tentativas e, nessa tentativa, a lista nunca apareceu.
- **Interpretação:** a demora combina com a requisição de horários: quando ela responde, a lista monta; quando falha, a página não mostra aviso nem tenta de novo. É interpretação a partir do medido, não leitura do código do servidor.
- **Não verificado:** a área logada do tutor e a confirmação do agendamento, porque exigem sessão e a inspeção isolada não tem login; reportados como não verificados, não como aprovados.
- **Registro entregue:** URL, momento, mensagens de console relevantes, requisições com seus códigos de resposta e métricas, separados em fato medido, interpretação e não verificado — sem nenhum token ou dado pessoal no texto.

## Limites honestos

- Esta skill não instala o Chrome DevTools MCP. Sem ele no ambiente, ela não executa — e a IA declara isso em vez de fingir uma inspeção.
- Inspeção headless não reproduz tudo que um usuário real vê (extensões, sessão, dispositivo); declare o que ficou fora do teste.
- Caso concreto: página que só quebra no celular com rede móvel lenta pode passar limpa no laboratório com rede rápida e máquina forte. Laboratório compara e reproduz; não substitui o aparelho real quando o defeito é do aparelho.
- Erro intermitente pode não aparecer na janela do teste: três carregamentos limpos não provam que o erro relatado não existe; provam que ele não ocorreu naquelas três vezes, naquele ambiente.

## Critério de pronto e evidência

Pronto quando: a ferramenta foi anunciada antes de começar; a inspeção rodou isolada e headless, sem perfil pessoal; console, rede e métricas foram capturados com URL e momento; fato medido, interpretação e não verificado estão separados no relatório; nenhum segredo ou dado pessoal foi registrado. Evidência: o relatório da inspeção com as leituras da ferramenta e o registro de uso — quem lê depois reproduz o teste e confere se o defeito continua.

## Erros comuns

- Inspecionar com o perfil pessoal "para já estar logado": mistura sessão, cache e extensão no resultado e expõe a conta ao processo.
- Reportar página que exigiu login como "sem erros": ela não foi verificada, foi barrada.
- Misturar interpretação com fato ("o servidor está mal configurado") quando o medido foi só um código de erro.
- Guardar o relatório sem URL e sem horário: ninguém reproduz, ninguém confere a correção.
- Copiar requisição inteira com token para o relatório.

## Privacidade

A inspeção roda sem perfil pessoal justamente para não tocar em conta, histórico e sessão do dono. O relatório registra o necessário ao diagnóstico — mensagens de erro, códigos de resposta, métricas — e nunca credencial, token, cookie ou dado pessoal que a página trafegue. Página que exige login só entra com decisão do dono e procedimento que não exponha segredo; na dúvida, ela fica como não verificada.
