# Testes — Automação 002

## Pesquisa inicial — 2026-12-05

Pesquisa profunda em dois relatórios (aluguel e compra), com valores lidos
em 05/12/2026. Resumo dos resultados:

| Categoria | Achados registrados | Destaque |
|---|---|---|
| Aluguel dentro do teto (R$ 600 de custo total) | 8 | Menor total: kitnet Sepetiba (Rua Floriano) R$ 350; kitnet Santa Cruz R$ 400 com água inclusa; kitnet Paciência (Rua Lidice) R$ 600 exatos |
| Aluguel — referência acima do teto | — | Menor total de apartamento em condomínio em Santa Cruz: R$ 684 (Estrada dos Palmares) |
| Compra — apartamentos | 35 | Santa Cruz: média R$ 139 mil (851 anúncios, 45 m², R$ 3,1 mil/m²); típico R$ 99 mil–R$ 146 mil |
| Compra — casas | 46 | Santa Cruz: de R$ 130 mil a R$ 1,44 mi; Sepetiba: de R$ 125 mil a R$ 3,56 mi |
| Compra — terrenos | 20 | De R$ 19,9 mil (128 m², Rua Nagib Assad) a R$ 15 mi (área industrial, 200.000 m²) |

Total de achados registrados em `dados/imoveis.md`: 109.

Detalhes por categoria e faixas de preço: ver `ANALISE/RESULTADOS.md`.

## Teste automatizado — 2026-12-05

Código real da automação criado em 2026-12-05 (Python 3.12, somente
biblioteca padrão, sem dependências externas — ver `requirements.txt`).
Comandos executados a partir de `AUTOMAÇÕES/AUTOMACAO_002/`, com as
saídas reais:

```
$ python3 scripts/validar_imoveis.py --check
Arquivo: /home/hatch/workspace/automacoes-muse-002/AUTOMACAO_002/dados/imoveis.md
  ALUGUEL: 8 (esperado 8)
  APTO: 35 (esperado 35)
  CASA: 46 (esperado 46)
  TERRENO: 20 (esperado 20)
Total de achados: 109 (esperado 109)
OK: dados/imoveis.md confere — contagens, preços, links e privacidade.
```

```
$ python3 scripts/validar_imoveis.py
Arquivo: /home/hatch/workspace/automacoes-muse-002/AUTOMACAO_002/dados/imoveis.md
  ALUGUEL: 8 (esperado 8)
  APTO: 35 (esperado 35)
  CASA: 46 (esperado 46)
  TERRENO: 20 (esperado 20)
Total de achados: 109 (esperado 109)
OK: dados/imoveis.md confere — contagens, preços, links e privacidade.
```

Exit code: 0 nas duas execuções.

Verificações do script:

- Contagens por categoria conferem com os totais da pesquisa inicial
  (8, 35, 46, 20; total 109).
- Todos os 109 achados têm preço (`Aluguel:` ou `Preço:`) e link
  (`Link:` com URL).
- Nenhum valor bloqueado aparece em `dados/imoveis.md` (nome completo,
  CPF, telefone).
- Correção aplicada durante o teste: a primeira versão do padrão de
  telefone casou com dígitos dentro de um ID de grupo do Facebook numa
  URL (falso positivo). O validador foi corrigido para ignorar o conteúdo
  das URLs na checagem de telefone/CPF, pois URLs são links públicos de
  anúncios. Após a correção, a validação passa com exit 0.

## Pendente de teste

- Primeira atualização semanal, prevista para 12 de dezembro de 2026
  (sábado): nova pesquisa nos portais, comparação com a pesquisa inicial
  (achados novos, achados que saíram do ar, mudanças de preço) e
  validação com `scripts/validar_imoveis.py`.
- Gráficos de série semanal, quando houver mais de uma semana de dados
  (ver `IMAGENS/README.md`).
