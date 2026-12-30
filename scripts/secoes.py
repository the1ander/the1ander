"""Gera as seções do README em assets/*.svg. Uso: python3 scripts/secoes.py"""
import json
import re
from pathlib import Path

from fundo import fundo

RAIZ = Path(__file__).resolve().parent.parent
TEMAS = {
    "dark": dict(VERDE="#3ddc84", LIMA="#a3d93b", CIANO="#22d3ee", AMAR="#f5c542", NEXO="#ff7a1a", GELO="#dbe7f5", FUNDO2="#7f9cc0", AZUL="#38b6ff", VERM="#ff4d57", OURO="#f0b454", CLARO="#f0f6fc", SUAVE="#a9b8ca", CARTAO="#161d29", RUA="#263447",
                 MAPA="#111925", ROTA="#3b5878", LINHA="#3b5878", SOMBRA="#000", FORCA=".55", BRILHO=".11"),
    "light": dict(VERDE="#12924f", LIMA="#5c8a0a", CIANO="#0891a8", AMAR="#b98504", NEXO="#f25c05", GELO="#64748b", FUNDO2="#7f9cc0", AZUL="#0a74d1", VERM="#d92632", OURO="#b06f0c", CLARO="#152235", SUAVE="#52637a", CARTAO="#ffffff", RUA="#d3dfed",
                  MAPA="#eef4fb", ROTA="#9db9d8", LINHA="#a9bfd8", SOMBRA="#1b3a63", FORCA=".18", BRILHO=".09"),
}
TEMA = ""


def linhas(itens, x, y, passo, tam=21, cor=None, extra=""):
    return "".join(f'<text x="{x}" y="{y + i * passo}" font-size="{tam}" fill="{cor or SUAVE}" {extra}>{t}</text>' for i, t in enumerate(itens))


def base(nome, w, h, alt, corpo, css="", brilho=True):
    defs, fcss, desenho = fundo(w, h, AZUL, FUNDO2, BRILHO, nome) if brilho else ("", "", "")
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{alt}">
<defs>{defs}
<filter id="sb" x="-15%" y="-15%" width="130%" height="140%"><feDropShadow dx="0" dy="7" stdDeviation="8" flood-color="{SOMBRA}" flood-opacity="{FORCA}"/></filter></defs>
<style>text{{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif}}
{fcss}{css}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
{desenho}
{corpo}
</svg>
'''
    (RAIZ / f"assets/{nome}-{TEMA}.svg").write_text(svg, encoding="utf-8")


def titulo(txt, sub=""):
    s = f'<text x="600" y="64" font-size="42" font-weight="800" text-anchor="middle" fill="{CLARO}">{txt}</text><rect x="564" y="84" width="72" height="5" rx="2.5" fill="{AZUL}"/>'
    if sub:
        s += f'<text x="600" y="128" font-size="23" text-anchor="middle" fill="{SUAVE}">{sub}</text>'
    return s


# --- O que eu faço
def faco():
    t = ["Desenvolvo sites, sistemas de gestão, automações e integrações para empresas",
         "que querem operar com mais controle. Atuo em três empresas:"]
    base("faco", 1200, 190, "O que eu faço. " + " ".join(t), titulo("O que eu faço") + linhas(t, 600, 132, 34, 25, CLARO, 'text-anchor="middle"'))
    for arq, nome, ramo, desc, site, cor in (
            ("empresa-apl", "APL Technology", "TECNOLOGIA", ["Software, sites, automação", "e rastreamento veicular"], "apltechnology.com.br", "#2f8dff" if TEMA == "dark" else "#1268d6"),
            ("empresa-cca", "CCA", "CARREGAMENTOS", ["Central de Carregamentos", "Avícolas: apanha de aves"], "ccacarregamentos.com.br", VERM),
            ("empresa-nexo", "Nexo Comex", "COMÉRCIO INTERNACIONAL", ["Importação da China para", "Brasil e Paraguai"], "nexocomex.com.br", NEXO)):
        corpo = (f'<rect x="14" y="8" width="372" height="256" rx="18" fill="{CARTAO}" filter="url(#sb)"/>'
                 f'<text x="35" y="54" font-size="16" font-weight="700" letter-spacing="2" fill="{cor}">{ramo}</text>'
                 f'<text x="35" y="104" font-size="36" font-weight="800" fill="{CLARO}">{nome}</text>' + linhas(desc, 35, 142, 30, 22)
                 + f'<rect x="34" y="196" width="332" height="50" rx="25" fill="{cor}" fill-opacity=".14"/>'
                 f'<text x="54" y="228" font-size="21" font-weight="600" fill="{CLARO}">{site}</text>'
                 f'<path class="s" d="M330 228L344 214M333 214H344V225" fill="none" stroke="{cor}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
        base(arq, 400, 282, f"{nome}: {' '.join(desc)}. Acessar {site}", corpo,
             ".s{animation:s 1s ease-in-out infinite alternate}@keyframes s{to{transform:translate(3px,-3px)}}", False)


# --- Projetos
ICONES = {
    "web": "M4 8H44V40H4ZM4 17H44M9 12.5H10M14 12.5H15M11 24H22V34H11ZM28 24H38M28 29H38M28 34H34",
    "dev": "M16 12L4 24L16 36M32 12L44 24L32 36M28 8L20 40",
    "site": "M24 4A20 20 0 1 1 24 44A20 20 0 1 1 24 4M4 24H44M24 4Q38 24 24 44Q10 24 24 4",
    "loja": "M3 7H10L16 31H38L43 14H12M19 40a2.5 2.5 0 1 0 .1 0M35 40a2.5 2.5 0 1 0 .1 0",
    "auto": "M27 3L9 27H22L20 45L39 20H26Z",
    "treino": "M24 8L46 18L24 28L2 18ZM11 23V35Q24 44 37 35V23M46 18V32",
}


def projetos():
    itens = [(AZUL, "web", "Sistemas web", ["Gestão de vendas, estoque,", "financeiro e operação em", "um só lugar."]),
             (VERDE, "dev", "Desenvolvimento", ["Software sob medida para o", "processo de cada empresa,", "do desenho ao suporte."]),
             (CIANO, "site", "Sites", ["Sites institucionais rápidos,", "com SEO e contato direto", "com o cliente."]),
             (AMAR, "loja", "Landing page e e-commerce", ["Páginas de campanha e lojas", "virtuais feitas para vender."]),
             (LIMA, "auto", "Automação", ["Rotinas e integrações que", "eliminam retrabalho e", "digitação repetida."]),
             (GELO, "treino", "Treinamento", ["Guias e capacitação para a", "equipe usar o sistema com", "segurança."])]
    c = titulo("Projetos")
    for i, (cor, ic, nome, desc) in enumerate(itens):
        x, y = 40 + (i % 3) * 380, 122 + (i // 3) * 234
        c += (f'<g transform="translate({x} {y})"><rect width="360" height="212" rx="14" fill="{CARTAO}" filter="url(#sb)"/><circle cx="48" cy="46" r="34" fill="{cor}" opacity=".14"/>'
              f'<path d="{ICONES[ic]}" transform="translate(24 22)" fill="none" stroke="{cor}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>'
              f'<text x="24" y="108" font-size="{25 if len(nome) < 20 else 23}" font-weight="700" fill="{CLARO}">{nome}</text>' + linhas(desc, 24, 138, 27, 20) + "</g>")
    base("projetos", 1200, 600, "Projetos. " + " ".join(f"{n}: {' '.join(d)}" for _, _, n, d in itens), c)


# --- Rastreamento
ICO_RASTREIO = ["M12 22C6 15 5 12 5 9a7 7 0 0 1 14 0C19 12 18 15 12 22ZM12 6.5a2.5 2.5 0 1 0 .1 0", "M2 13H7L10 5L14 20L17 13H22",
                "M7 2H17V22H7ZM11 18.5H13", "M6 17a2 2 0 1 0 .1 0M18 3a2 2 0 1 0 .1 0M8 19H15Q19 19 19 15.5T15 12H9Q5 12 5 8.5T9 5H16"]


def rastreio():
    rota = "M70 400L150 340L190 340L250 280L250 220L330 190L400 190L455 250L530 215"
    ruas = "M30 340H560M30 280H560M30 220H560M150 140V445M250 140V445M330 140V445M455 140V445M30 420L330 165M190 445L560 190M400 165L560 330"
    cam = f'<rect x="-15" y="-9" width="19" height="16" rx="2" fill="{NEXO}"/><path d="M5 -4h6l5 5v6H5z" fill="{CLARO}"/><circle cx="-9" cy="9" r="3.4" fill="{CLARO}"/><circle cx="10" cy="9" r="3.4" fill="{CLARO}"/>'
    c = titulo("Rastreamento veicular", "Rastreadores e plataforma de monitoramento")
    c += (f'<rect x="40" y="172" width="520" height="270" rx="14" fill="{MAPA}" filter="url(#sb)"/><clipPath id="mp"><rect x="40" y="172" width="520" height="270" rx="14"/></clipPath><g clip-path="url(#mp)"><rect x="40" y="172" width="520" height="270" fill="{MAPA}"/><g transform="translate(0 28)">'
          f'<path d="{ruas}" stroke="{RUA}" stroke-width="7" fill="none"/><path d="{rota}" stroke="{ROTA}" stroke-width="6" fill="none" stroke-linejoin="round"/>'
          f'<path class="r" d="{rota}" pathLength="100" stroke="{AZUL}" stroke-width="4" fill="none" stroke-linejoin="round"/>')
    for i, (x, y) in enumerate(((150, 340), (330, 190), (530, 215))):
        c += f'<circle class="o" cx="{x}" cy="{y}" r="22" fill="{AZUL}" style="animation-delay:{i * .7:.1f}s"/><path d="M{x} {y}C{x - 16} {y - 20} {x - 11} {y - 36} {x} {y - 36}S{x + 16} {y - 20} {x} {y}Z" fill="{AZUL}"/><circle cx="{x}" cy="{y - 23}" r="5" fill="#fff"/>'
    c += f'<g class="v" style="offset-path:path(\'{rota}\')">{cam}</g></g></g>'
    itens = [("Rastreadores", "Instalação, configuração e ativação em frotas"), ("Monitoramento e telemetria", "Posição e dados do veículo em mapa e painel"),
             ("Equipe em campo", "Aplicativo próprio, que funciona sem sinal"), ("Rotas", "Ordem de atendimento calculada por região")]
    for i, (a, b) in enumerate(itens):
        y = 200 + i * 66
        c += (f'<path d="{ICO_RASTREIO[i]}" transform="translate(606 {y - 20}) scale(1.35)" fill="none" stroke="{AZUL}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
              f'<text x="656" y="{y}" font-size="25" font-weight="700" fill="{CLARO}">{a}</text><text x="656" y="{y + 28}" font-size="21" fill="{SUAVE}">{b}</text>')
    base("rastreamento", 1200, 480, "Rastreamento veicular e plataforma de monitoramento. " + ". ".join(f"{a}: {b}" for a, b in itens), c,
         ".r{stroke-dasharray:100;animation:r 14s linear infinite}@keyframes r{0%{stroke-dashoffset:100}85%,100%{stroke-dashoffset:0}}"
         ".v{offset-rotate:0deg;offset-distance:100%;animation:v 14s linear infinite}@keyframes v{0%{offset-distance:0%}85%,100%{offset-distance:100%}}"
         ".o{transform-box:fill-box;transform-origin:center;opacity:.25;animation:o 2.2s ease-out infinite}@keyframes o{from{transform:scale(.2);opacity:.7}to{transform:scale(1.3);opacity:0}}")


# --- Arquitetura e dados
def dados():
    tab = {"empresa": (50, 180, ["id", "nome"]), "unidade": (50, 340, ["id", "empresa_id", "cidade"]),
           "usuario": (300, 180, ["id", "unidade_id", "perfil"]), "veiculo": (300, 350, ["id", "unidade_id", "placa"]),
           "evento": (550, 180, ["id", "usuario_id", "criado_em"]), "posicao": (550, 350, ["veiculo_id", "instante", "lat_lon"])}
    lig = ["M140 288V340", "M230 400H265V240H300", "M230 420H300", "M480 240H550", "M480 410H550"]
    c = titulo("Arquitetura e dados", "Especialidade em modelagem, arquitetura para empresas e grandes volumes de dados")
    for i, d in enumerate(lig):
        c += f'<path d="{d}" fill="none" stroke="{LINHA}" stroke-width="2"/><path class="g" d="{d}" pathLength="100" fill="none" stroke="{AMAR if i % 2 else VERDE}" stroke-width="3.5" stroke-linecap="round" style="animation-delay:-{i * .5}s"/>'
    for i, (n, (x, y, cs)) in enumerate(tab.items()):
        cor, h = (VERDE if i % 2 == 0 else AMAR), 40 + 32 * len(cs) + 4
        c += (f'<g transform="translate({x} {y})"><rect width="180" height="{h}" rx="9" fill="{CARTAO}" filter="url(#sb)"/><path d="M0 36V9Q0 0 9 0H171Q180 0 180 9V36Z" fill="{cor}" fill-opacity=".2"/>'
              f'<text x="14" y="25" font-size="19" font-weight="700" fill="{CLARO}">{n}</text>')
        for j, k in enumerate(cs):
            chave = "PK" if k == "id" else "FK" if k.endswith("_id") else ""
            c += f'<text x="14" y="{63 + j * 32}" font-size="18" fill="{SUAVE}">{k}</text><text x="166" y="{62 + j * 32}" font-size="13" font-weight="700" text-anchor="end" fill="{cor}">{chave}</text>'
        c += "</g>"
    itens = [("Modelagem multiempresa", ["Uma base para várias empresas e", "unidades, com acesso por perfil."]),
             ("Grandes volumes de dados", ["Partições, índices e consultas", "pensadas para milhões de registros."]),
             ("Segurança e continuidade", ["Backup, auditoria e monitoramento", "desde o desenho da arquitetura."])]
    for i, (a, b) in enumerate(itens):
        y = 208 + i * 104
        c += f'<path d="M775 {y - 20}V{y + 54}" stroke="{VERDE}" stroke-width="3" stroke-linecap="round"/><text x="794" y="{y}" font-size="24" font-weight="700" fill="{CLARO}">{a}</text>' + linhas(b, 794, y + 28, 25, 20)
    c += f'<text x="390" y="512" font-size="16" text-anchor="middle" fill="{SUAVE}">Esquema ilustrativo</text>'
    # certificações em tags
    marca = lambda n: re.search(r' d="([^"]+)"', (RAIZ / f"assets/icones/{n}.svg").read_text())[1]
    tags = [("MySQL", marca("mysql"), "#6fa8d6" if TEMA == "dark" else "#4479A1", True), ("Data Science", "M3 3V21H21M7 16L11 11L14 14L20 6M20 6H16M20 6V10", VERDE, False),
            ("OpenAI", marca("openai"), CLARO, True), ("RAG", "M13 21H4V2H12L17 7V9M12 2V7H17M15.5 12a4 4 0 1 0 .1 0M18.5 19L22 22.5", AMAR, False)]
    larg = [150, 188, 138, 110]  # medidas de cada tag
    c += f'<text x="600" y="566" font-size="21" font-weight="700" text-anchor="middle" fill="{CLARO}">Certificações</text>'
    x = 600 - (sum(larg) + 16 * (len(tags) - 1)) / 2
    for (n, d, cor, cheio), w in zip(tags, larg):
        pinta = f'fill="{cor}"' if cheio else f'fill="none" stroke="{cor}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'
        c += (f'<g transform="translate({x:.0f} 586)"><rect width="{w:.0f}" height="46" rx="23" fill="{CARTAO}" filter="url(#sb)"/><path d="{d}" transform="{"translate(13 1) scale(1.8)" if n == "MySQL" else "translate(18 11)"}" {pinta}/>'
              f'<text x="{66 if n == "MySQL" else 52}" y="30" font-size="19" font-weight="600" fill="{CLARO}">{n}</text></g>')
        x += w + 16
    base("dados", 1200, 665, "Arquitetura e dados. " + " ".join(f"{a}: {' '.join(b)}" for a, b in itens) + ". Certificações: MySQL, Data Science, OpenAI e RAG", c,
         ".g{stroke-dasharray:14 86;animation:g 3s linear infinite}@keyframes g{from{stroke-dashoffset:100}to{stroke-dashoffset:0}}")


# --- Stacks
def stacks():
    itens = [("claude", "Claude"), ("paperlessngx", "Paperless-ngx"), ("fluxer", "Fluxer"), ("nodedotjs", "Node.js"), ("fastapi", "FastAPI"), ("rust", "Rust"), ("typescript", "TypeScript"), ("react", "React"),
             ("python", "Python"), ("php", "PHP"), ("postgresql", "PostgreSQL"), ("mysql", "MySQL"), ("docker", "Docker"), ("linux", "Linux"), ("githubactions", "GitHub Actions"), ("javascript", "JavaScript")]
    clarear = {"rust": "#f0a37a", "paperlessngx": "#4fb866", "fluxer": "#8d89ff", "postgresql": "#7d9bff", "mysql": "#6fa8d6", "python": "#5b9bd5", "typescript": "#4b94e0"}
    c = titulo("Stacks", "Tecnologias de uso diário em projetos e operação")
    for i, (a, n) in enumerate(itens):
        svg = (RAIZ / f"assets/icones/{a}.svg").read_text()
        d, cor = re.search(r' d="([^"]+)"', svg)[1], (TEMA == "dark" and clarear.get(a)) or re.search(r'fill="(#\w+)"', svg)[1]
        x, y = 40 + (i % 8) * 141.5, 178 + (i // 8) * 152
        c += (f'<g transform="translate({x} {y})"><rect width="130" height="136" rx="14" fill="{CARTAO}" filter="url(#sb)"/>'
              f'<path d="{d}" fill="{cor}" transform="translate(37 24) scale(2.33)"/><text x="65" y="115" font-size="16.5" font-weight="600" text-anchor="middle" fill="{CLARO}">{n}</text></g>')
    base("stacks", 1200, 500, "Stacks: " + ", ".join(n for _, n in itens), c)


# --- Atividade
CORES = {"Python": "#4b8fd0", "HTML": "#e8663f", "CSS": "#8a5cd0", "JavaScript": "#f1dc4e", "TypeScript": "#36b3f5", "Shell": "#7fd45a", "PHP": "#8f94d8", "SQL": "#e8b04f", "Rust": "#e39a6f", "PowerShell": "#2f6fc4"}


def atividade():
    dados_ = json.loads((RAIZ / "scripts/atividade.json").read_text())
    c, css = titulo("Atividade", "Linguagens em cada empresa"), ".w{transform-origin:330px 0;animation:w 1.4s ease-out backwards}@keyframes w{from{transform:scaleX(0)}}"
    usadas = []
    for i, (emp, ls) in enumerate(dados_.items()):
        y, x = 184 + i * 62, 330.0
        c += f'<text x="306" y="{y + 23}" font-size="24" font-weight="700" text-anchor="end" fill="{CLARO}">{emp}</text><clipPath id="k{i}"><rect x="330" y="{y}" width="820" height="32" rx="16"/></clipPath><g clip-path="url(#k{i})"><g class="w" style="animation-delay:{i * .25}s">'
        for lang, p in ls:
            c += f'<rect x="{x:.1f}" y="{y}" width="{820 * p + 1:.1f}" height="32" fill="{CORES.get(lang, "#8a97a8")}"/>'
            x += 820 * p
            if lang not in usadas:
                usadas.append(lang)
        c += "</g></g>"
    larg = [len(n) * 11 + 34 for n in usadas]
    x = 600 - (sum(larg) + 12 * (len(larg) - 1)) / 2
    for n, w in zip(usadas, larg):
        cor = CORES.get(n, "#8a97a8")
        c += f'<rect x="{x:.0f}" y="380" width="{w:.0f}" height="36" rx="18" fill="{cor}" fill-opacity=".28"/><text x="{x + w / 2:.0f}" y="404" font-size="18" font-weight="600" text-anchor="middle" fill="{CLARO}">{n}</text>'
        x += w + 12
    base("atividade", 1200, 440, "Linguagens em cada empresa: " + "; ".join(f"{e}: {', '.join(l for l, _ in ls)}" for e, ls in dados_.items()), c, css)


def contato():
    c = (f'<rect x="24" y="20" width="44" height="44" rx="8" fill="#2f8dff"/><text x="46" y="53" font-size="30" font-weight="800" text-anchor="middle" fill="#fff">in</text>'
         f'<text x="88" y="51" font-size="25" font-weight="700" fill="{CLARO}">Vamos conversar no LinkedIn</text>'
         f'<path d="M466 50L482 34M469 34H482V47" fill="none" stroke="{AZUL}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
    base("contato", 530, 110, "Vamos conversar no LinkedIn", f'<rect x="10" y="6" width="510" height="84" rx="42" fill="{CARTAO}" filter="url(#sb)"/><g transform="translate(20 6)">{c}</g>', brilho=False)


if __name__ == "__main__":
    for TEMA, cores in TEMAS.items():
        globals().update(cores)
        for f in (faco, projetos, rastreio, dados, stacks, atividade, contato):
            f()
