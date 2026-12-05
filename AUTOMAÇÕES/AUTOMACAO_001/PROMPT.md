# Prompt — Automação 001

## Prompt original

Em 4 de dezembro de 2026, o responsável perguntou:

> "Qual complexidade de automação você pode fazer? O que sugere para mim? Sem nada relacionado a minha agenda que eu fiz. Gosto de fluxos agenticos, pode ver pelos conectores que foram adicionados"

Depois, no mesmo dia, definiu a tarefa:

> "Quero que analise initerruptamente vagas de acordo com meu perfil e me inscreva nos processos seletivos e me informe qual etapa do processo seletivo esta, se for aprovado, se vai ter entrevista, data hora. Meus currículos são coloque o que mais se adequar a cada vaga."

Em 4 de dezembro de 2026, o responsável escolheu: auto-candidatura somente para nota 80 ou mais.

Em 5 de dezembro de 2026, o responsável definiu: somente Indeed por enquanto; mora em Santa Cruz, RJ, e quer vagas de Santa Cruz até no máximo o Centro do Rio; como iniciante, não se apega a salário, mas não aceita abaixo de um salário mínimo.

## Prompt reproduzível

Prompt executor do agendamento `indeed-vagas-triagem-6h` (a cada 6 horas), responsável Gabriel, morador de Santa Cruz, Rio de Janeiro.

Escopo fechado em 4 de dezembro de 2026:

- Fonte: somente Indeed, por enquanto. Não usar LinkedIn, Gupy, Catho ou outros.
- Região: de Santa Cruz, RJ, até no máximo o Centro do Rio. Aceitar Santa Cruz, Zona Oeste, Zona Norte e Centro/Caju/São Cristóvão dentro desse limite de distância. Rejeitar local além do Centro.
- Salário: piso de R$ 1.621,00, salário mínimo nacional de 2026 (Decreto 12.797/2025). Se o salário informado for abaixo de R$ 1.621, descartar. Se não for informado, marcar "a verificar" e não descartar só por isso, mas não usar salário como ponto positivo.
- Auto-candidatura: somente para nota 80 ou mais, sem limite diário (limite de 3 por dia removido em 5 de dezembro de 2026). Nota 70-79: somente registrar, sem candidatar. Abaixo de 70: registrar como descartada, com motivo.
- Currículos: A Técnico em Química para laboratório/controle de qualidade; B Mecânico para mecânico/eletromecânico de manutenção; C Soldador para soldador E6013/E7018 e oxicorte; D Caldeireiro para caldeireiro/montagem; Completo somente para vaga ampla ou portal de CV único.
- Regras de honestidade: respeitar que a vivência na Ternium foi por observação em caldeiraria/soldagem, não execução profissional. Não atribuir experiência comprovada que não consta no currículo. Ignorar a divergência de data de início da Ternium entre os currículos, por instrução do responsável em 4 de dezembro de 2026.
- Nunca inventar requisitos, salário, link, e-mail de destino ou data de entrevista. Se a descrição completa não abrir, marcar "a verificar — link não lido" e não candidatar como se estivesse confirmada. Se a candidatura exigir login, captcha, teste ou e-mail sem endereço visível, registrar como bloqueada e avisar, sem fingir candidatura.
- Não confundir uma vaga parecida de outro site com a vaga exata do alerta do Indeed. Somente pontuar a vaga exata a partir do seu próprio link e da sua descrição completa. Vaga parecida não vale como verificação da vaga do alerta.

A cada execução:

1. Verificar novos alertas do Indeed no Gmail e novas vagas no Indeed para os termos: mecânico de manutenção, eletromecânico, soldador, caldeireiro, técnico em química, desenhista industrial / AutoCAD, auxiliar de manutenção, auxiliar mecânico, ajudante de soldador, trainee manutenção, jovem aprendiz técnico, auxiliar de produção industrial. Os termos de nível de entrada foram incluídos porque o responsável se declarou iniciante em 4 de dezembro de 2026; os cargos de nível pleno que exigem 2 a 4 anos de experiência comprovada raramente chegam a 80 para o perfil dele, como mostrou a Savixx.
2. Tirar duplicata por link exato, ou título + empresa + local. Já avaliadas: Savixx Eletromecânico Industrial Caju R$ 4.000-5.000, nota revisada cerca de 55 após leitura completa — exige experiência comprovada em CCM, inversores, pneumática e sensores; não candidatar. Flexpoli Mecânico de Manutenção Industrial R$ 2.600 e Cladtek Analista de Desenho Industrial: notas preliminares 74 e 68, somente com título, empresa e salário, sem leitura da descrição completa do anúncio exato do Indeed; não candidatar sem ler o anúncio exato. Uma busca na web em 4 de dezembro não retornou o anúncio exato da Flexpoli no Indeed, e a página de Analista de Desenho Industrial encontrada não nomeava a Cladtek como empregadora, embora pedisse SolidWorks 3D, levantamento de campo complexo e estudo de elementos finitos — acima da experiência atual dele, que é AutoCAD 2D em topografia.
3. Ler a descrição completa de cada vaga nova, pontuar de 0 a 100 com os critérios da ficha (função 0-30, experiência 0-20, local 0-15, salário 0-15, formação 0-10, risco negativo 0-10), escrever o motivo em uma frase e classificar.
4. Para nota 80 ou mais, candidatar com o currículo certo, dentro do limite diário, e registrar vaga, empresa, link, CV usado, data, nota e status.
5. Registrar todas as avaliadas na Planilha Muse_Registro_Operacional e no Notion Central Automações Muse, quando acessível. Se o registro falhar, manter o registro mínimo no chat e no log da execução, sem inventar que foi registrado.
6. Verificar no Gmail respostas de recrutadores sobre candidaturas já feitas e atualizar a etapa: triagem, entrevista, aprovado/reprovado, com data e hora quando informadas.
7. Entregar no chat somente o que mudou e merece atenção: nova vaga 80+ com candidatura feita, mudança de etapa, aprovação ou convite para entrevista. Se não houver nada novo relevante, ficar em silêncio nesta execução, sem relatório de rotina.

Parar este monitoramento quando o responsável disser "PARAR TUDO", pedir para parar, ou confirmar que foi contratado. Não repetir candidatura já feita.
