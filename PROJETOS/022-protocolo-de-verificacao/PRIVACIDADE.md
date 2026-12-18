# PRIVACIDADE.md — O que nunca entra em arquivo público

Fronteira entre o método público e a operação privada de quem usa o protocolo. Serve para publicar a skill, o exemplo e a medição agregada sem expor estado externo real, números reais, decisões internas nem dado de pessoa. Exemplo fictício único: biblioteca comunitária fictícia catalogando doações.

## O que nunca entra em arquivo público

- Estado externo real: memória do agente, checklist, planilha de registro, caderno de regras e arquivo de projeto com fato, decisão e distinção da sua operação.
- Números reais de operação: contagens, totais, percentuais e status do seu trabalho, mesmo rotulados e conferidos. Público é o formato da medição agregada com exemplo fictício, não o seu número.
- Registro real de afirmações, conferências e vereditos, com datas, fontes internas e quem afirmou, executou ou verificou.
- Correções e regras internas do dono, decisões de prioridade e exceções permanentes preenchidas com os seus valores.
- Nome, documento, contato ou qualquer identificador de pessoa real — dono, executor, verificador, voluntário ou cliente. Documento pessoal só aparece mascarado com X (XXX.XXX.XXX-XX), nunca com dígito real nem fictício plausível.
- Credencial, senha, token ou chave, em configuração, registro, prompt ou exemplo. Segredo mora no cofre ou na variável de ambiente; no máximo, a referência a onde ele mora.
- Biografia de quem opera disfarçada de exemplo: trajetória, formação, emprego, restrições e valores reais com nome trocado continuam sendo dado pessoal. Exemplo é fictício, de outra área e outra trajetória, e declarado.

## O que pode entrar

- O método: as seis regras, a entrevista de adaptação, os portões, os limites e o roteiro de testes, genéricos e adaptáveis por placeholders.
- Configuração de exemplo só com placeholders e padrões seguros, comentada campo a campo.
- Exemplo preenchido fictício e declarado, de área distante da operação de quem publica, com números que fecham entre si.
- Medição agregada em formato genérico — contagens de afirmações, conferências, leituras de volta e atualizações no mesmo ciclo, com denominador e período — ilustrada com valores fictícios declarados, sem nada específico de operação real.
- Modelo de registro, checklist e metodologia vazios de dado real, prontos para outra pessoa adaptar.

## Onde fica cada dado

| Dado | Onde fica | Quem vê |
|---|---|---|
| Método, entrevista, limites, testes | Arquivo público desta pasta | Qualquer pessoa |
| Exemplo fictício e medição ilustrativa | Arquivo público, declarados fictícios | Qualquer pessoa |
| Configuração preenchida | Ambiente privado de quem usa | Dono e agente |
| Estado externo real e registro de afirmações | Memória, checklist ou arquivo privado do projeto | Quem executa, quem verifica e o dono |
| Regras internas e decisões do dono | Estado externo privado | Equipe do trabalho |
| Credencial de fonte ou sistema | Cofre ou variável de ambiente | Só o processo que precisa dela |

## Exemplo que reprova e versão que passa (fictício)

Reprova — registro real publicado como se fosse exemplo:

```text
- 2026-04-27 · veredito · lista de 190 títulos conferida por
  nome real da voluntária, documento XXX.XXX.XXX-XX mascarado só no
  fim, planilha interna com os totais reais da biblioteca e a regra
  interna de quem decide prioridade · fonte: registro real da operação
```

Reprova porque expõe pessoa identificável, operação real e regra interna, mesmo com o documento parcialmente mascarado: máscara pela metade e contexto real continuam identificando. Também reprovaria trocar só o nome e manter trajetória, números e decisões reais — biografia com nome trocado é dado pessoal.

Passa — mesmo método, exemplo fictício declarado:

```text
- 2026-04-27 · veredito · leitura de volta de 38 fichas (20% de 190)
  contra livro, etiqueta e prateleira; 2 erros corrigidos e
  reconferidos 2 de 2 · rótulo: fato conferido · fonte: fichas, livros
  e prateleiras do caso fictício · quem: voluntário fictício que não
  catalogou o lote
```

Passa porque ensina o formato completo — cobertura declarada, erro, reconferência, separação executor × verificador — sem pessoa, número ou regra de operação real. Documento, quando o formato precisa aparecer, só como máscara X completa: XXX.XXX.XXX-XX.

## Como conferir antes de publicar

1. Varredura por tipo: procurar nome de pessoa, documento com dígito, contato, credencial, caminho local de arquivo e número que só a sua operação teria.
2. Varredura de biografia: reler cada exemplo perguntando se ele poderia ser reconhecido como a trajetória de alguém real com nome trocado; se puder, trocar área, valores e trajetória, não só o nome.
3. Conferir placeholders: configuração pública só com `<...>` e padrões seguros; exemplo preenchido só com valores fictícios declarados.
4. Leitura de volta após publicar: reler o arquivo no lugar público, não no rascunho, e conferir que o que saiu é o que foi revisado — pelo protocolo, com verificador independente quando a publicação leva o seu nome.

## Se vazar

Remover do arquivo público o quanto antes, registrar o vazamento no estado externo privado (o que vazou, onde, por quanto tempo, quem pode ter visto) e corrigir a regra que permitiu — correção vira regra registrada, como manda o protocolo. Limite honesto: histórico público e cópias já baixadas não são desfeitos pela remoção; por isso a conferência antes de publicar, com leitura de volta e verificador independente no que leva o seu nome, vale mais que qualquer limpeza depois. Credencial vazada se revoga e se troca, não só se apaga do arquivo.
