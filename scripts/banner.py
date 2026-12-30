"""Gera assets/banner-{dark,light}.svg (chuva de tokens + logo) e assets/sobre.svg (pergaminho + olho).
Rodar só quando mudar texto ou arte: python3 scripts/banner.py"""
import base64
import math
import random
from pathlib import Path

from fundo import fundo

RAIZ = Path(__file__).resolve().parent.parent
random.seed(11)
CICLO = 16  # s
FRASES = ["Sites e landing pages que geram contato", "Sistemas e ERP para controlar a operação",
          "Automações que eliminam retrabalho", "Integrações entre as ferramentas da empresa"]
CX, CY = 945, 208  # centro da logo

TEMAS = {
    "dark": dict(azul="#38b6ff", claro="#f0f6fc", suave="#a9b8ca", brilho=".11", logo="logo-apl-cca-escuro"),
    "light": dict(azul="#0a74d1", claro="#152235", suave="#52637a", brilho=".09", logo="logo-apl-cca"),
}


def chama(a, b, forca, n=19):
    """Contorno em labaredas ao redor de uma amêndoa a x b."""
    pts = []
    for i in range(n * 2):
        ang = math.pi * i / n
        c, q = math.cos(ang), math.sin(ang)
        sobe = 1.35 if q < 0 else .7
        r = random.uniform(.35, 1.15) * forca * sobe if i % 2 else random.uniform(0, .15) * forca
        ang2 = random.uniform(-.09, .09) if i % 2 else 0
        c, q = math.cos(ang + ang2), math.sin(ang + ang2)
        pts.append((c * (a + r * .9), math.copysign(abs(q) ** 1.35, q) * b + q * r - r * .45))
    m = [((p[0] + r[0]) / 2, (p[1] + r[1]) / 2) for p, r in zip(pts, pts[1:] + pts[:1])]
    return f"M{m[-1][0]:.0f} {m[-1][1]:.0f}" + "".join(f"Q{p[0]:.0f} {p[1]:.0f} {q[0]:.0f} {q[1]:.0f}" for p, q in zip(pts, m)) + "Z"

def fibras():
    s = ""
    for i in range(70):
        a = 2 * math.pi * i / 70 + random.uniform(-.03, .03)
        r1, r2 = random.uniform(12, 24), random.uniform(42, 60)
        s += f"M{math.cos(a) * r1:.0f} {math.sin(a) * r1:.0f}L{math.cos(a) * r2:.0f} {math.sin(a) * r2:.0f}"
    return s

def banner(t):
    fd, fcss, desenho = fundo(1200, 420, t["azul"], "#7f9cc0", t["brilho"], "banner")
    logo = base64.b64encode((RAIZ / f"assets/{t['logo']}.png").read_bytes()).decode()
    fr = "".join(f'<text class="fr" x="60" y="304" style="animation-delay:{i * 4}s">{f}</text>' for i, f in enumerate(FRASES))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 420" role="img" aria-label="Anderson Poltronieri da Luz, software sob medida. APL Technology, Centro de Tecnologia CCA Carregamentos e Nexo Comex">
<defs>
{fd}
</defs>
<style>
text{{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif}}
{fcss}
.fr{{font-size:29px;font-weight:600;fill:{t['azul']};opacity:0;animation:fr {CICLO}s infinite}}
@keyframes fr{{0%{{opacity:0;transform:translateY(10px)}}3%,22%{{opacity:1;transform:none}}25%,100%{{opacity:0;transform:translateY(-10px)}}}}
@media (prefers-reduced-motion:reduce){{.fdq,.fr{{animation:none}}.fr:first-of-type{{opacity:1}}}}
</style>
{desenho}
<image x="735" y="102" width="420" height="211" href="data:image/png;base64,{logo}"/>
<text x="60" y="124" font-size="66" font-weight="800" fill="{t['claro']}">Anderson</text>
<text x="60" y="194" font-size="66" font-weight="800" fill="{t['claro']}">Poltronieri da Luz</text>
<text x="60" y="246" font-size="27" fill="{t['suave']}">Software sob medida para empresas</text>
<g>{fr}</g>
<text x="60" y="368" font-size="19" font-weight="600" fill="{t['claro']}">APL Technology · Centro de Tecnologia CCA Carregamentos · Nexo Comex</text>
</svg>
'''

TOPICOS = [
    ("Formação", ["Graduado em Ciências Biológicas pela UTFPR e em", "Análise e Desenvolvimento de Sistemas pela Unipar."]),
    ("Hoje", ["Empreendimento nos ramos de software e de", "comércio internacional."]),
    ("Experiências", ["Produção digital no agronegócio e", "marketing empresarial."]),
    ("Hobbies", ["Tolkien, World of Warcraft, música,", "Counter-Strike 2 e Deadlock."]),
]


def torre():
    """Silhueta em tinta; metade direita espelhada. Origem no eixo da torre."""
    d = ("M-1 432H112L98 408L92 380L86 408H78L70 338L84 330L80 304L68 318L58 316L52 246L66 238L62 212L52 226L46 224"
         "L42 184L60 176C84 160 92 120 66 44C70 92 62 128 44 146C32 157 14 160 -1 160Z")
    janelas = "".join(f'<path d="M{x} {y}v-9q2.5 -5 5 0v9z" fill="#d9772b"/>' for x, y in
                      ((-2.5, 200), (-16, 262), (11, 262), (-2.5, 292), (-27, 350), (22, 350), (-2.5, 372)))
    riscos = "M-40 186H40M-50 230H50M-66 322H66M-76 384H76M0 210V276M-30 326L-34 380M30 326L34 380"
    return (f'<path d="M-195 432L-160 392L-140 408L-104 350L-80 384L-50 360L60 372L92 344L128 398L150 378L195 432Z" fill="#4a2209" opacity=".32" transform="scale(.86 1)"/><g transform="scale(.62 1)">'
            f'<path d="{d}" fill="#210d04"/><path d="{d}" transform="scale(-1 1)" fill="#210d04"/>'
            f'<path d="{riscos}" stroke="#6b3a17" stroke-width="1.5" opacity=".6"/>{janelas}</g>'
            f'<path d="M-168 432H168" stroke="#210d04" stroke-width="3" stroke-linecap="round"/>')


def sobre():
    fontes = "".join(
        f'@font-face{{font-family:{fam};font-weight:{peso};src:url(data:font/woff2;base64,'
        f'{base64.b64encode((RAIZ / f"assets/fontes/{arq}.woff2").read_bytes()).decode()})}}'
        for fam, peso, arq in (("Titulo", 400, "titulo"), ("Texto", 400, "texto"), ("Texto", 700, "texto-bold")))
    papel = base64.b64encode((RAIZ / "assets/pergaminho.webp").read_bytes()).decode()
    linhas, y = "", 162
    for rotulo, itens in TOPICOS:
        linhas += f'<text x="378" y="{y}" font-size="30" font-weight="700" fill="#4f1203" stroke="#4f1203" stroke-width=".7">{rotulo}</text>'
        for item in itens:
            linhas += f'<text x="584" y="{y}" font-size="26">{item}</text>'
            y += 32
        y += 11
    alt = "Sobre mim. " + ". ".join(f"{r}: {' '.join(i)}" for r, i in TOPICOS)
    z = 'style="animation-delay:0s"'
    amendoa = "M-172 0Q-70 -96 0 -96T172 0Q70 96 0 96T-172 0Z"
    return f'''<svg fill="#260f03" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 460" role="img" aria-label="{alt}">
<defs>
<radialGradient id="k"><stop offset="0" stop-color="#b8420c" stop-opacity=".5"/><stop offset="1" stop-color="#b8420c" stop-opacity="0"/></radialGradient>
<radialGradient id="g"><stop offset="0" stop-color="#fff3b0"/><stop offset=".22" stop-color="#ffc21a"/><stop offset=".5" stop-color="#ff6a00"/><stop offset=".8" stop-color="#b81400"/><stop offset="1" stop-color="#3d0500"/></radialGradient>
<filter id="b" x="-30%" y="-30%" width="160%" height="160%"><feTurbulence type="fractalNoise" baseFrequency=".022 .035" numOctaves="3" seed="4"/><feDisplacementMap in="SourceGraphic" scale="48" xChannelSelector="R" yChannelSelector="G"/><feGaussianBlur stdDeviation="5"/></filter>
<filter id="b3" x="-30%" y="-30%" width="160%" height="160%"><feTurbulence type="fractalNoise" baseFrequency=".03 .045" numOctaves="3" seed="9"/><feDisplacementMap in="SourceGraphic" scale="38" xChannelSelector="R" yChannelSelector="G"/><feGaussianBlur stdDeviation="2.2"/></filter>
<filter id="b2"><feGaussianBlur stdDeviation="2"/></filter>
<clipPath id="a"><path d="{amendoa}"/></clipPath>
</defs>
<style>
{fontes}text{{font-family:Texto,Palatino,Georgia,serif}}.ti{{font-family:Titulo,Palatino,serif}}
.pu{{animation:pu 8s ease-in-out infinite}}
@keyframes pu{{0%,6%{{transform:none}}11%,20%{{transform:translate(50px,0)}}26%,35%{{transform:translate(-50px,0)}}41%,47%{{transform:none}}52%,61%{{transform:translate(0,-34px)}}67%,76%{{transform:translate(0,34px)}}82%,89%{{transform:translate(36px,-20px)}}95%,100%{{transform:none}}}}
.l1{{animation:l 2.6s ease-in-out infinite alternate}}.l2{{animation:l 1.9s ease-in-out infinite alternate-reverse}}
@keyframes l{{from{{transform:scale(.97,.93) rotate(-1deg)}}to{{transform:scale(1.03,1.08) rotate(1deg)}}}}
@media (prefers-reduced-motion:reduce){{.pu,.l1,.l2{{animation:none}}}}
</style>
<image width="1200" height="460" href="data:image/webp;base64,{papel}"/>
<g transform="translate(190 0)">{torre()}</g>
<ellipse cx="190" cy="102" rx="100" ry="76" fill="url(#k)"/>
<g transform="translate(190 102) scale(.25)" opacity=".92"><g>
<g class="l1" {z}><path d="{chama(178, 92, 84)}" fill="#a81200" filter="url(#b)"/></g>
<g class="l2" {z}><path d="{chama(172, 88, 66)}" fill="#ff4d00" opacity=".9" filter="url(#b3)"/></g>
<g class="l1" {z}><path d="{chama(166, 84, 40)}" fill="#ffb01f" opacity=".85" filter="url(#b3)"/></g>
<path d="{amendoa}" fill="#260300"/>
<g clip-path="url(#a)"><g class="pu" {z}><ellipse rx="150" ry="98" fill="url(#g)"/><path d="{fibras()}" stroke="#ffe27a" stroke-width="1.6" opacity=".55"/>
<path d="M0 -88Q27 0 0 88Q-27 0 0 -88Z" fill="#ffdf6b" filter="url(#b2)"/><path d="M0 -84Q21 0 0 84Q-21 0 0 -84Z" fill="#050000"/></g></g>
</g></g>
<text class="ti" x="378" y="98" font-size="54">Sobre mim</text>
<path d="M380 116H1130" stroke="#5a2a0c" stroke-width="2" opacity=".6"/>
{linhas}
</svg>
'''


if __name__ == "__main__":
    for nome, tema in TEMAS.items():
        (RAIZ / f"assets/banner-{nome}.svg").write_text(banner(tema), encoding="utf-8")
    (RAIZ / "assets/sobre.svg").write_text(sobre(), encoding="utf-8")
