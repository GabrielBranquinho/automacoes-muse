# Limitações — Automação 002

## Limitações conhecidas

- **Disponibilidade em tempo real não é confirmada.** Nenhum anunciante é contatado e nenhum imóvel tem a disponibilidade confirmada por telefone ou visita. Anúncios de OLX/Facebook/Deztop podem já estar alugados ou vendidos, especialmente os de julho–setembro/2026.
- **Anúncios mudam e expiram em dias.** Os valores são da data de corte (05/12/2026 na pesquisa inicial). Uma semana depois, parte dos achados pode não existir mais.
- **Cobertura por índice, não anúncio a anúncio.** Parte dos achados vem de páginas de lista (`index`), sem abertura do anúncio individual — por exemplo, as kitnets "Brisa" (Sepetiba), Santa Margarida (Cosmos) e Rua Lidice (Paciência), e vários achados de casas e terrenos em listas de agregadores. Os valores vêm da lista, com a data indicada.
- **Dados incompletos nos anúncios.** Vários anúncios não informam condomínio, IPTU, área, mobiliado ou data de publicação. Esses campos ficam como "não informado" — a automação não preenche por inferência, mas isso significa que o custo total real de alguns achados depende de confirmação.
- **Preços divergentes entre fontes.** Kitnet "Brisa" em Sepetiba: R$ 420 / R$ 440 / R$ 450 conforme a fonte. Rua Waldyr Sant'Anna, 92, Santa Cruz: total de R$ 649 no QuintoAndar vs. condomínio de R$ 321–322 em Wimoveis/Mdebarros (total ~R$ 970–971) — esse anúncio NÃO é usado como achado ≤ R$ 600. Apartamento de Sepetiba por R$ 520.200 (52 m²): inconsistente em R$/m² com o outro exemplo do mesmo portal.
- **Facebook Marketplace não verificado ao vivo.** Exige login. Só há indícios via índice de busca.
- **Sem apartamentos individuais com preço em Paciência, Cosmos e Inhoaíba.** Na pesquisa inicial, só foram encontradas as médias do VivaReal por bairro (Paciência R$ 132,5 mil; Cosmos R$ 142,0 mil; Inhoaíba R$ 187,0 mil) e dois exemplos em Sepetiba.
- **Sem casas com preço individual em Campo Grande.** A lista do QuintoAndar para a Estrada Guandu do Sapé foi localizada, mas sem preços extraídos.
- **Segurança por bairro não avaliada.** Não foi encontrada estatística oficial por bairro; nenhum dado verificável permite comparar os bairros nesse quesito. Comentários isolados em redes sociais não são usados como avaliação.
- **Tarifa e horários atuais do trem/ônibus não verificados em fonte oficial.** Os tempos citados (~95–100 min no parador, 15–30 min de intervalo) vêm de Moovit/Wikipédia.
- **Financiamento e taxas são de fontes secundárias.** Taxa da Caixa SBPE (~10,92% a.a. + TR) e teto do SFH (R$ 1,5 mi vs R$ 2,25 mi) divergem entre fontes; os valores exatos de escritura/registro para preços baixos (R$ 100 mil–R$ 300 mil) não foram simulados. Confirmar na Caixa antes de fechar.
- **Sem gráficos ainda.** A série semanal ainda não existe; os gráficos serão adicionados quando houver mais de uma semana de dados. Ver `IMAGENS/README.md`.
- **A pesquisa não substitui a visita.** Estado do imóvel (infiltração, encanamento, etc.), documentação do proprietário e condições do contrato só se verificam presencialmente.

## Solução de problemas

| Problema | O que fazer |
|---|---|
| Anúncio não abre ou portal falha | Registrar o erro e não inventar o anúncio. Usar outro portal ou a página de lista, indicando a fonte. |
| Preço ou condomínio não informado | Registrar "não informado" e não preencher por inferência. |
| Preços divergentes entre fontes | Registrar a faixa e anotar a divergência; não resolver silenciosamente. |
| Achado da semana anterior sumiu | Marcar como "saiu do ar" na atualização semanal, sem apagar o registro histórico em `ANALISE/RESULTADOS.md`. |
| `validar_imoveis.py` falha | Ler a saída, corrigir `dados/imoveis.md` (contagem, preço ou link faltando, valor bloqueado) e rodar de novo. Não publicar números até passar. |
| Nenhum achado novo dentro do teto na semana | Verificar a cobertura das buscas antes de concluir que não há nada. Anúncios nessa faixa são escassos e expiram rápido. |
| Dúvida sobre financiamento ou custos | Não simular sem fonte. Consultar a simulação oficial da Caixa e a aba "Financiamento e custos" da página Space. |

## Status

Implementada, não Validada. Primeira atualização semanal prevista para 12 de dezembro de 2026 (sábado).
