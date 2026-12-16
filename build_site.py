#!/usr/bin/env python3
"""Gera as versões web (hospedada e local) a partir do manual em Markdown.

Uso: python3 build_site.py
Saídas: docs/index.html (GitHub Pages) e local/index.html (uso local).
Sem dependências externas: converte o subconjunto de Markdown usado no manual.
"""
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "manual" / "Manual-de-configuracao-e-sigilo-do-Scout.md"

CSS = """
:root{--bg:#0f172a;--card:#111c33;--text:#e5edf9;--muted:#9fb3cc;--accent:#38bdf8;--border:#243656}
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;background:var(--bg);color:var(--text);line-height:1.65}
main{max-width:880px;margin:0 auto;padding:2.5rem 1.25rem 4rem}
h1{font-size:2rem;line-height:1.2}h2{margin-top:2.2rem;border-bottom:1px solid var(--border);padding-bottom:.4rem}
a{color:var(--accent)}blockquote{background:var(--card);border-left:4px solid var(--accent);margin:1rem 0;padding:.8rem 1rem;border-radius:0 8px 8px 0}
code{background:#1e293b;padding:.1rem .35rem;border-radius:4px}
table{border-collapse:collapse;width:100%;margin:1rem 0}th,td{border:1px solid var(--border);padding:.5rem .7rem;text-align:left}
th{background:var(--card)}.badge{display:inline-block;background:var(--card);border:1px solid var(--border);border-radius:999px;padding:.15rem .7rem;color:var(--muted);font-size:.85rem}
footer{color:var(--muted);font-size:.9rem;margin-top:3rem;border-top:1px solid var(--border);padding-top:1rem}
"""

def inline(text):
    text = html.escape(text)
    text = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    return text

def convert(md):
    out, lines, i = [], md.splitlines(), 0
    while i < len(lines):
        line = lines[i].rstrip()
        if not line or line == "---":
            i += 1; continue
        if line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.match(r"^-+$", c.replace(":", "")) for c in cells):
                    rows.append(cells)
                i += 1
            out.append("<table>")
            for ri, row in enumerate(rows):
                tag = "th" if ri == 0 else "td"
                out.append("<tr>" + "".join(f"<{tag}>{inline(c)}</{tag}>" for c in row) + "</tr>")
            out.append("</table>")
            continue
        if line.startswith("# "):
            out.append(f"<h1>{inline(line[2:])}</h1>")
        elif line.startswith("## "):
            out.append(f"<h2>{inline(line[3:])}</h2>")
        elif line.startswith("### "):
            out.append(f"<h3>{inline(line[4:])}</h3>")
        elif line.startswith("> "):
            out.append(f"<blockquote>{inline(line[2:])}</blockquote>")
        elif re.match(r"^- \[ \] ", line):
            out.append(f"<p>☐ {inline(line[6:])}</p>")
        elif line.startswith("- "):
            items = []
            while i < len(lines) and lines[i].startswith("- "):
                items.append(f"<li>{inline(lines[i][2:].rstrip())}</li>"); i += 1
            out.append("<ul>" + "".join(items) + "</ul>")
            continue
        elif re.match(r"^\d+\. ", line):
            items = []
            while i < len(lines) and re.match(r"^\d+\. ", lines[i]):
                items.append(f"<li>{inline(re.sub(r'^\\d+\\. ', '', lines[i].rstrip()))}</li>"); i += 1
            out.append("<ol>" + "".join(items) + "</ol>")
            continue
        else:
            out.append(f"<p>{inline(line)}</p>")
        i += 1
    return "\n".join(out)

def page(body, badge):
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Manual de configuração e sigilo do Scout</title>
<style>{CSS}</style>
</head>
<body>
<main>
<p><span class="badge">{badge}</span></p>
{body}
<footer>Manual de configuração e sigilo do Scout — níveis verde, amarelo e vermelho. As políticas oficiais da Meta e do Muse prevalecem sobre este manual.</footer>
</main>
</body>
</html>
"""

def main():
    body = convert(SRC.read_text(encoding="utf-8"))
    (ROOT / "docs" / "index.html").write_text(page(body, "Versão hospedada · GitHub Pages"), encoding="utf-8")
    (ROOT / "local" / "index.html").write_text(page(body, "Versão local · sem envio de dados"), encoding="utf-8")
    print("docs/index.html e local/index.html gerados")

if __name__ == "__main__":
    main()
