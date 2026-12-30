"""Gera assets/pergaminho.webp. Requer Pillow e numpy; rodar só para mudar a textura."""
import numpy as np
from PIL import Image, ImageFilter

W, H = 2400, 920
rng = np.random.default_rng(21)


def malha(nx, ny):
    a = Image.fromarray(rng.random((ny + 3, nx + 3)).astype("float32"))
    return np.asarray(a.resize((W, H), Image.BICUBIC))


def fbm(base, oitavas, prop=1.0):
    s, amp, tot = 0, 1.0, 0
    for o in range(oitavas):
        n = base * 2 ** o
        s = s + amp * malha(max(1, int(n * prop)), max(1, int(n * H / W)))
        tot += amp
        amp *= 0.55
    s = s / tot
    return (s - s.min()) / (s.max() - s.min())


def borrar(a, r):
    return np.asarray(Image.fromarray((np.clip(a, 0, 1) * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(r))) / 255


y, x = np.mgrid[0:H, 0:W].astype("float32")
# borda rasgada: distância até a margem, deformada por ruído
dist = np.minimum.reduce([x, W - x, y, H - y]) + (fbm(14, 6) - .5) * 60 + (fbm(90, 3) - .5) * 14 - 26
alfa = np.clip(dist / 2.5, 0, 1)

nuvem, media, fina = fbm(3, 5), fbm(16, 6), fbm(150, 4)
fibra = fbm(30, 5, .22) * .5 + fbm(26, 5, 5) * .5
grao = rng.normal(0, 1, (H, W))
altura = media * .5 + fina * .35 + fibra * .35

# dobras: vincos verticais e um horizontal, levemente tortos
torto = (fbm(5, 4) - .5) * 26
vinco = np.zeros((H, W))
for pos, eixo in ((W * .335, x), (W * .665, x), (H * .5, y)):
    d = eixo + torto - pos
    vinco += np.exp(-(d / 3) ** 2) * -.55 + np.exp(-((d - 7) / 5) ** 2) * .35 - np.exp(-(d / 60) ** 2) * .10
vinco *= .45 + .55 * media

gy, gx = np.gradient(borrar(altura / altura.max(), 1.2))
relevo = np.clip((gx + gy) * 9, -.5, .5)
tom = .60 + (nuvem - .5) * .42 + (media - .5) * .26 + (fibra - .5) * .20 + relevo * .42 + vinco * .30 + grao * .018

# manchas de umidade: contorno mais escuro
m = fbm(5, 4)
tom -= np.exp(-((m - .66) / .012) ** 2) * .07 + (m > .66) * .035
# pintas de idade
tom -= np.clip((fbm(120, 2) - .80) * 6, 0, 1) * .22

paleta = np.array([[58, 30, 12], [122, 78, 38], [178, 128, 72], [214, 170, 108], [236, 203, 148]], "float32")
t = np.clip(tom, 0, 1) * 4
i = np.clip(t.astype(int), 0, 3)
f = (t - i)[..., None]
rgb = paleta[i] * (1 - f) + paleta[i + 1] * f

# queimado irregular nas margens
q = np.clip((dist + (fbm(9, 5) - .5) * 110) / 125, 0, 1) ** .75
rgb = rgb * q[..., None] + np.array([30, 12, 4]) * (1 - q[..., None])
fio = np.clip(1 - dist / 9, 0, 1)[..., None] * .7
rgb = rgb * (1 - fio) + np.array([14, 5, 2]) * fio

out = np.dstack([np.clip(rgb, 0, 255), alfa * 255]).astype("uint8")
Image.fromarray(out).save("assets/pergaminho.webp", quality=80, method=6)
