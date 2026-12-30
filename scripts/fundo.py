"""Fundo único do perfil: brilho azul/vermelho e caracteres apagados caindo devagar."""
import random

PALAVRAS = ["TOKEN", "APL", "CCA", "NEXO", "SELECT", "DEPLOY", "API", "ERP", "COMMIT", "ASYNC"]
GLIFOS = "01{}/=;$#*+アイウエカキサシ"


def fundo(w, h, azul, verm, brilho, semente):
    """Devolve (defs, css, desenho). Só usa ids com prefixo 'fd'."""
    rng = random.Random(semente)
    n = round(w / 38)
    cols = ""
    for i in range(n):
        x = 14 + i * (w - 28) / (n - 1)
        k = rng.randint(9, 15)
        letras = [rng.choice(GLIFOS) for _ in range(k)]
        if i % 3 == 0:
            p = rng.choice(PALAVRAS)
            letras[k - len(p) - 1:k - 1] = p
        d = (h + 335) / rng.uniform(32, 60)  # mesma velocidade em qualquer altura
        ts = "".join(f'<tspan x="{x:.0f}" dy="21" fill-opacity="{(j + 1) / k:.2f}">{c}</tspan>' for j, c in enumerate(letras))
        cols += f'<text class="fdq" fill="{verm if i % 4 == 0 else azul}" style="animation-duration:{d:.1f}s;animation-delay:-{rng.uniform(0, d):.1f}s">{ts}</text>'

    def grad(i, cor):
        return f'<radialGradient id="fd{i}"><stop offset="0" stop-color="{cor}" stop-opacity="{brilho}"/><stop offset="1" stop-color="{cor}" stop-opacity="0"/></radialGradient>'

    defs = grad(1, azul) + grad(2, verm) + f'''
<linearGradient id="fdx"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".1" stop-color="#fff" stop-opacity=".8"/><stop offset=".9" stop-color="#fff" stop-opacity=".8"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<linearGradient id="fdy" x2="0" y2="1"><stop offset="0"/><stop offset=".22" stop-opacity="0"/><stop offset=".78" stop-opacity="0"/><stop offset="1"/></linearGradient>
<mask id="fdm"><rect width="{w}" height="{h}" fill="url(#fdx)"/><rect width="{w}" height="{h}" fill="url(#fdy)"/></mask>'''
    css = (".fdq{font:600 17px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;text-anchor:middle;animation:fdq 14s linear infinite}"
           f"@keyframes fdq{{from{{transform:translateY(-325px)}}to{{transform:translateY({h + 10}px)}}}}")
    e = "".join(f'<ellipse cx="{w * c:.0f}" cy="{h / 2:.0f}" rx="{w / 4:.0f}" ry="{h / 2:.0f}" fill="url(#fd{i})"/>' for i, c in ((1, .25), (2, .75)))
    return defs, css, f'{e}<g mask="url(#fdm)"><g opacity=".2">{cols}</g></g>'
