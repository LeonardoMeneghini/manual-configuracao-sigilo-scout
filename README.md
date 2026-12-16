# Manual de configuração e sigilo do Scout

Manual com recomendações e níveis de sigilo (**verde**, **amarelo** e **vermelho**) para configurar o Scout (Muse) ao lidar com materiais comuns, confidenciais e sigilosos — incluindo a regra de LGPD adotada pelo Leonardo, checklist pré-envio, frases prontas e links para as políticas oficiais da Meta e do Muse.

> **Regra central:** apagar depois ajuda, mas não transforma a conversa em ambiente sigiloso. Para sigilo de verdade, a proteção tem que existir **antes** do envio.

## Estrutura

| Pasta | Conteúdo |
|---|---|
| `manual/` | Texto-fonte do manual em Markdown |
| `docs/` | **Versão hospedada** — site estático publicado via GitHub Pages |
| `local/` | **Versão local** — mesmo site para rodar na sua máquina, sem enviar dados |
| `build_site.py` | Gera `docs/index.html` e `local/index.html` a partir do Markdown |

## Versão hospedada (website)

O site é publicado automaticamente pelo GitHub Pages a partir da pasta `docs/` (workflow em `.github/workflows/pages.yml`). Após o primeiro push, ative em **Settings → Pages → Source: GitHub Actions**, se ainda não estiver ativo.

## Versão local

Opção 1 — abrir o arquivo direto no navegador:

```text
local/index.html
```

Opção 2 — servidor local (Python 3, sem dependências):

```bash
cd local
python3 server.py
# abra http://localhost:8000
```

No Windows, também dá para usar `local\run-local.bat`.

## Atualizar o conteúdo

1. Edite `manual/Manual-de-configuracao-e-sigilo-do-Scout.md`.
2. Rode `python3 build_site.py` para regenerar as versões hospedada e local.
3. Faça commit e push; o GitHub Pages republica sozinho.

A verificação das políticas da Meta/Muse é feita mensalmente (dia 15) pelo Scout; se algo relevante mudar, o manual é atualizado.
