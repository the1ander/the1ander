"""Atualiza scripts/atividade.json: proporção de linguagens por empresa, nos
repositórios em que the1ander tem commits. Grava só nome de linguagem e proporção.
Uso: python3 scripts/atividade.py  (usa o login local do gh)"""
import json
import subprocess
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

# {"Empresa": ["org" ou "dono/repo", ...]}; fica fora do git
EMPRESAS = json.loads(Path(__file__).with_name("fontes.local.json").read_text())
JUNTAR = {"PLpgSQL": "SQL", "Mako": None, "Mermaid": None, "Makefile": None, "Batchfile": None,
          "RouterOS Script": None, "Go Template": None, "Procfile": None, "Dockerfile": None}


def gh(*a):
    r = subprocess.run(["gh", *a], capture_output=True, text=True)
    return json.loads(r.stdout) if r.returncode == 0 and r.stdout.strip() else None


def ler(repo):
    pessoas = gh("api", f"repos/{repo}/contributors?per_page=100") or []
    n = sum(p["contributions"] for p in pessoas if p.get("login") == "the1ander")
    return (n, gh("api", f"repos/{repo}/languages") or {}) if n else (0, {})


saida = {}
for empresa, fontes in EMPRESAS.items():
    repos = []
    for f in fontes:
        repos += [f] if "/" in f else [r["nameWithOwner"] for r in gh("repo", "list", f, "--limit", "200", "--source", "--json", "nameWithOwner")]
    soma = Counter()
    with ThreadPoolExecutor(8) as ex:
        for n, langs in ex.map(ler, repos):
            total = sum(langs.values())
            for lang, tam in langs.items():
                nome = JUNTAR.get(lang, lang)
                if nome:
                    soma[nome] += n ** .5 * tam / total
    top = soma.most_common(5)
    tot = sum(v for _, v in top)
    saida[empresa] = [[k, round(v / tot, 3)] for k, v in top]
Path(__file__).with_name("atividade.json").write_text(json.dumps(saida, ensure_ascii=False, indent=1) + "\n")
print(json.dumps(saida, ensure_ascii=False))
