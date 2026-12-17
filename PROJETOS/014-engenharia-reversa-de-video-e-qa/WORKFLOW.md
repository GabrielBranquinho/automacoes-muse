# Workflow

1. Vídeo de referência (arquivo local)
2. Extrair áudio, frames e metadados (FFmpeg/FFprobe)
3. Transcrever só com rota verificável
4. Timeline + JSON de análise
5. Regras de edição aplicáveis (sem copiar conteúdo)
6. Produzir com as regras
7. QA gate: técnica, legenda, identidade, ritmo, afirmações
8. Corrigir e re-checar; só então aprovar/publicar

```mermaid
graph TD
 A[Referência] --> B[Frames + áudio + metadados]
 B --> C[Timeline mensurável]
 C --> D[Regras de edição]
 D --> E[Produção]
 E --> F{QA gate}
 F -- falha verificável --> E
 F -- passa --> G[Aprovação e publicação]
```
