# Privacidade — Vigia de estado

- O vigia guarda só o hash sha256 dos arquivos de estado; o conteúdo é lido localmente para hashear, não sai do script nem é registrado. Trade-off declarado em relação à versão por metadados, que não lia bytes mas perdia gravação de mesmo tamanho no mesmo segundo.
- Conteúdo é lido pelo agente apenas pela via oficial da superfície, com as permissões dela — o vigia não é atalho para ler banco ou arquivo interno.
- Script modelo e configuração só têm placeholders: nenhum nome, conta, caminho pessoal, chat ou código de ninguém.
- Linha de base e registro de despertar ficam na pasta de controle local de quem instala; não são enviados a terceiros pelo vigia.
- Quem reproduz troca todos os placeholders pelos próprios valores e não publica os seus.
