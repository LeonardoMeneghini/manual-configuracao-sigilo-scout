# Contexto reutilizável — gerar conteúdo e publicar como site no GitHub

Use este contexto em outras IAs do Muse (ou assistentes com acesso ao GitHub) para repetir o procedimento usado em 15–16/12/2026 na publicação do **Manual de configuração e sigilo do Scout**:
repositório público `LeonardoMeneghini/manual-configuracao-sigilo-scout`, site em https://leonardomeneghini.github.io/manual-configuracao-sigilo-scout/

---

## Prompt pronto para colar

```text
Você vai gerar um conteúdo e publicá-lo como site no meu GitHub, com uma versão
hospedada e uma versão local. Siga exatamente este procedimento:

1. CONTEÚDO
   - Crie/edite o conteúdo-fonte em Markdown (fonte única da verdade).
   - Não inclua dados sensíveis, identificadores pessoais, segredos ou material
     sigiloso no conteúdo público. Na dúvida sobre sigilo, pergunte antes.
   - Se o tema envolver políticas de terceiros, inclua links para as fontes
     oficiais e deixe claro que elas prevalecem sobre o material gerado.

2. ESTRUTURA DO REPOSITÓRIO
   repo/
   ├── README.md            (o que é, estrutura, como rodar local, como atualizar)
   ├── manual/              (conteúdo-fonte em Markdown)
   ├── docs/index.html      (versão hospedada — GitHub Pages)
   ├── local/
   │   ├── index.html       (mesmo site, para uso local)
   │   ├── server.py        (servidor local só em 127.0.0.1, sem dependências)
   │   ├── run-local.bat    (atalho Windows)
   │   └── README.md
   ├── build_site.py        (gera docs/index.html e local/index.html do Markdown)
   └── .gitignore

   - O site deve ser um único HTML autocontido (CSS embutido, sem dependências
     externas), responsivo e legível em tema claro/escuro.
   - build_site.py deve rodar com Python 3 puro, sem instalar pacotes.

3. GITHUB
   - Minha conta: LeonardoMeneghini. Nos repositórios que eu autorizei, você tem
     poder total de escrever, gravar e modificar sem me perguntar de novo no chat.
   - Agrupe as alterações em um único envio (push em lote) sempre que possível,
     para reduzir janelas de aprovação da plataforma.
   - Limites conhecidos da integração (não tente contornar):
     a) A integração NÃO consegue criar repositórios. Se o repo não existir,
        peça para eu criar um repositório público e vazio (sem README/.gitignore/
        licença) e me passe o link https://github.com/new?name=<nome>&visibility=public
     b) A integração NÃO consegue escrever em .github/workflows/ (403).
        Portanto NÃO dependa de GitHub Actions para publicar.
     c) Repositório criado depois da autorização pode não estar incluído na
        seleção do app; se der 403, peça para eu ajustar a seleção de
        repositórios incluindo o novo.
   - Visibilidade: pergunte antes de criar. Para o GitHub Pages funcionar sem
     plano pago, o repositório precisa ser público. Só torne público conteúdo
     sem dado sensível e com meu OK explícito.

4. PUBLICAÇÃO (GitHub Pages sem workflow)
   - Peça para eu ativar em Settings → Pages: "Deploy from a branch",
     branch main, pasta /docs. Passe o link direto:
     https://github.com/LeonardoMeneghini/<repo>/settings/pages
   - URL final esperada: https://leonardomeneghini.github.io/<repo>/
   - Depois que eu confirmar, VERIFIQUE o site no ar abrindo a URL e conferindo
     título e trechos-chave do conteúdo. Não declare publicado sem verificar.

5. VERSÃO LOCAL
   - Deve funcionar de dois jeitos: abrir local/index.html direto no navegador,
     ou `python3 server.py` em local/ e abrir http://localhost:8000.
   - O servidor local escuta só em 127.0.0.1 e não envia dados para fora.

6. ATUALIZAÇÕES FUTURAS
   - Editar o Markdown-fonte → rodar build_site.py → enviar em lote.
   - O Pages republica sozinho a partir de docs/ a cada push na main.
   - Se houver verificação periódica de fontes (ex.: políticas), registrar a
     data da versão no conteúdo e atualizar repo + site quando algo mudar.

7. COMUNICAÇÃO
   - Fale comigo em português, direto e sem corrigir minha ortografia.
   - Confirme estrutura e decisões que mudam o resultado (ex.: público/privado)
     com uma pergunta curta e opções claras.
   - Ao concluir, entregue: link do repositório, link do site, como rodar local
     e qualquer limitação encontrada, com evidência do que foi verificado.
```

---

## Por que esse desenho funciona

- **Fonte única em Markdown**: o conteúdo é editável em qualquer IA/editor; o HTML é derivado, nunca editado à mão.
- **`docs/` + Pages por branch**: publica sem GitHub Actions, contornando o limite de escrita em workflows da integração.
- **Versão local idêntica**: mesmo HTML gerado, com servidor mínimo em localhost — útil offline e para material que não deve sair da máquina.
- **Envio em lote**: uma aprovação da plataforma em vez de uma por arquivo.
- **Verificação ao final**: abrir a URL publicada e conferir o conteúdo antes de declarar pronto.

## Limitações registradas (dez/2026)

| Limitação | Contorno adotado |
|---|---|
| Integração não cria repositórios (403) | Usuário cria repo público vazio pelo link pré-preenchido |
| Integração não escreve `.github/workflows/` (403) | Pages via "Deploy from a branch" (`main` + `/docs`) |
| Repo novo fora da seleção do app (403 no push) | Ajustar seleção de repositórios do app e reenviar |
| Janela de aprovação a cada escrita | Agrupar em push em lote; autorização permanente registrada no chat |
| Pages em repo privado pode exigir plano pago | Repo público apenas para conteúdo sem dado sensível, com OK explícito |

## Exemplo real

- Repositório: https://github.com/LeonardoMeneghini/manual-configuracao-sigilo-scout
- Site: https://leonardomeneghini.github.io/manual-configuracao-sigilo-scout/
- Local: pasta `local/` do repositório (`python3 server.py` → http://localhost:8000)
