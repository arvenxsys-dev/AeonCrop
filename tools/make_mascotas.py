"""Corta las hojas de Flow (fondo celeste liso) en dibujos sueltos y transparentes:
personajes en 12 poses, lo propio de cada especie y los íconos en 3 momentos.

Uso:  python tools/make_mascotas.py <carpeta_raw>
  <cultivo>_{moverse,usar,reaccionar}.*  → assets/mascotas/<cultivo>/<pose>.png
  <cultivo>_especie.*                    → assets/mascotas/<cultivo>/{planta,flor,fruto,rama}.png
  icono_<nombre>.*                       → assets/mascotas/iconos/<nombre>_{0,1,2}.png
y arma assets/mascotas/<cultivo>/i_<nombre>.png: el ícono abierto con lo propio del cultivo.
"""
import glob
import os
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from PIL import Image
from scipy import ndimage as nd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "mascotas")
POSES = {"moverse": ("quieta", "paso1", "paso2", "salta"),
         "usar": ("agarra", "tira", "apunta", "levanta"),
         "reaccionar": ("saluda", "celebra", "piensa", "duerme")}
ESPECIE = ("planta", "flor", "fruto", "rama")
VIDRIO = {"fenologia", "ia_mas", "datos", "vista_previa", "aeonlab"}   # lo celeste de adentro es del dibujo
SOLOS = {("fenologia", 0), ("fenologia", 1), ("plantas", 0)}           # acostados: centrados aparte, a su tamaño
ALTO = {"trigo": 470}                                                  # el más alto, por sus barbas (los demás, 450)
VOLTEAR = {("tomate", "tira")}                                         # salió mirando al otro lado


def limpia(path, huecos=True):
    a = np.asarray(Image.open(path).convert("RGB")).astype(float)
    if a.shape[1] > 1400:
        a = np.asarray(Image.open(path).convert("RGB").resize((1024, 1024 * a.shape[0] // a.shape[1]),
                                                             Image.LANCZOS)).astype(float)
    b = np.median(a[:20].reshape(-1, 3), 0)
    m = np.sqrt(((a - b) ** 2).sum(2)) < 26
    lab, k = nd.label(m)
    bg = lab == lab[4, 4]
    if huecos:
        bg |= np.isin(lab, 1 + np.nonzero(nd.sum(m, lab, range(1, k + 1)) > 120)[0])
    # El borde de cada dibujo es su contorno oscuro: se toma el color más oscuro cercano
    # y se separa de la mezcla con el celeste.
    ed = nd.binary_dilation(bg, iterations=2) & ~bg
    lum = np.where(bg, 999, a.sum(2))
    best, f = lum.copy(), a.copy()
    for dy in range(-3, 4):
        for dx in range(-3, 4):
            q = np.roll(lum, (dy, dx), (0, 1))
            z = q < best
            best[z] = q[z]
            f[z] = np.roll(a, (dy, dx), (0, 1))[z]
    v = f - b
    t = np.clip(((a - b) * v).sum(2) / np.maximum((v * v).sum(2), 1), 0, 1)
    al = np.where(bg, 0, 1.)
    al[ed] = t[ed]
    a[ed] = f[ed]
    return np.dstack([a, al * 255]).astype(np.uint8)


def grupos(im, cual, n):
    """Separa la hoja en n dibujos: cada pieza va al grupo que dice cual(cx, cy)."""
    m = nd.binary_dilation(im[..., 3] > 50, iterations=3)
    lab, k = nd.label(m)
    size = nd.sum(m, lab, range(1, k + 1))
    boxes = nd.find_objects(lab)
    ids, main = {g: [] for g in range(n)}, {}
    for i in np.argsort(-size):
        y, x = boxes[i]
        g = cual((x.start + x.stop) / 2, (y.start + y.stop) / 2)
        if size[i] < 60:
            continue
        ids[g].append(i + 1)
        main.setdefault(g, (x.start + x.stop) / 2)
    out = []
    for g in range(n):
        c = im.copy()
        c[~np.isin(lab, ids[g]), 3] = 0
        ys, xs = np.nonzero(c[..., 3] > 40)
        out.append((c, (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1), int(main[g])))
    return out


def guarda(im, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    im.quantize(256, method=Image.Quantize.FASTOCTREE).save(path, optimize=True)


def cuadrante(h, w):
    return lambda x, y: (2 if y > h / 2 else 0) + (1 if x > w / 2 else 0)


def hoja(path):
    who, tipo = os.path.splitext(os.path.basename(path))[0].split("_", 1)
    if who == "icono":
        im = limpia(path, tipo not in VIDRIO)
        xs = np.nonzero((im[..., 3] > 50).any(0))[0]
        x0, w3 = xs[0], (xs[-1] + 1 - xs[0]) / 3
        ps = grupos(im, lambda x, y: min(2, int((x - x0) / w3)), 3)
        top, bot = min(b[1] for _, b, _ in ps), max(b[3] for _, b, _ in ps)
        half = max(max(cx - b[0], b[2] - cx) for _, b, cx in ps)
        side = max(2 * half, bot - top) + 12
        for k, (c, b, cx) in enumerate(ps):
            if (tipo, k) in SOLOS:
                w, h = b[2] - b[0], b[3] - b[1]
                lado = max(w, h) + 12
                o = Image.new("RGBA", (lado, lado))
                o.paste(Image.fromarray(c, "RGBA").crop(b), ((lado - w) // 2, (lado - h) // 2))
            else:
                o = Image.new("RGBA", (side, side))
                pad = (side - (bot - top)) // 2
                o.paste(Image.fromarray(c, "RGBA").crop((cx - side // 2, bot - side + pad, cx - side // 2 + side,
                                                         bot + pad)))
            guarda(o.resize((288, 288), Image.LANCZOS), os.path.join(OUT, "iconos", f"{tipo}_{k}.png"))
        return tipo
    im = limpia(path)
    ps = grupos(im, cuadrante(*im.shape[:2]), 4)
    if tipo == "especie":
        for (c, b, _), n in zip(ps, ESPECIE):
            r = Image.fromarray(c, "RGBA").crop(b)
            r.thumbnail((220, 220), Image.LANCZOS)
            guarda(r, os.path.join(OUT, who, n + ".png"))
        return who
    for (c, (x0, y0, x1, y1), _), n in zip(ps, POSES[tipo]):
        col = (c[..., 3] > 99).sum(0)                       # el centro es el del cuerpo, sin los brazos
        w = np.nonzero(col > col.max() * .55)[0]
        cx = int((w[0] + w[-1]) / 2)
        if (who, n) == ("tomate", "tira"):                  # una rayita gris que quedó entre las manos
            rgb = c[..., :3].astype(int)
            c[(rgb.min(2) > 120) & (np.ptp(rgb, 2) < 60) & (np.arange(c.shape[1]) < x0 + 110), 3] = 0
        alto = ALTO.get(who, 450)
        o = Image.fromarray(c, "RGBA").crop((cx - (alto + 8) * 6 // 11, y1 - alto, cx + (alto + 8) * 6 // 11, y1 + 8))
        if (who, n) in VOLTEAR:
            o = o.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
        guarda(o.resize((300, 275), Image.LANCZOS), os.path.join(OUT, who, n + ".png"))
    return who


def arma(who):
    """Íconos abiertos con la flor, el fruto, la planta o la rama del cultivo (medidas sobre 400)."""
    k = 288 / 400

    def icono(n):
        return Image.open(os.path.join(OUT, "iconos", n + "_2.png")).convert("RGBA")

    def pone(o, parte, x, y, lado, abajo=False):
        p = Image.open(os.path.join(OUT, who, parte + ".png")).convert("RGBA")
        p = p.crop(p.getbbox())
        e = lado * k / max(p.size)
        p = p.resize((max(1, round(p.width * e)), max(1, round(p.height * e))), Image.LANCZOS)
        o.alpha_composite(p, (max(0, round(x * k - p.width / 2)),
                              max(0, round(y * k - (p.height if abajo else p.height / 2)))))

    def listo(n, o):
        guarda(o, os.path.join(OUT, who, f"i_{n}.png"))

    o = icono("fenologia")
    pone(o, "flor", 200, 110, 138)
    listo("fenologia", o)
    o = icono("cosecha")
    base, fr = np.asarray(o), Image.new("RGBA", o.size)
    for x, y in ((110, 118), (158, 112), (206, 116), (84, 146), (134, 148), (184, 150), (228, 142)):
        pone(fr, "fruto", x, y, 74)
    f = np.asarray(fr).copy()
    yy, xx = np.mgrid[:288, :288] / k
    borde = 143 + 42 * np.sin(np.pi * np.clip((xx - 50) / 300, 0, 1))      # el borde de adelante del canasto
    f[(yy > borde) | ((base[..., :3].min(2) > 185) & (base[..., 3] > 0)), 3] = 0
    o.alpha_composite(Image.fromarray(f, "RGBA"))
    listo("cosecha", o)
    o = icono("rendimiento")
    pone(o, "fruto", 77, 269, 92, True)
    listo("rendimiento", o)
    fondo = Image.new("RGBA", (288, 288))
    pone(fondo, "planta", 96, 326, 185, True)
    fondo.alpha_composite(icono("plantas"))
    listo("plantas", fondo)
    o = icono("tiempo")
    for x, n in ((105, "rama"), (200, "flor"), (295, "fruto")):
        pone(o, n, x, 203, 78)
    listo("tiempo", o)
    o = icono("variedades")
    pone(o, "fruto", 136, 255, 92)
    listo("variedades", o)
    fondo = Image.new("RGBA", (288, 288))
    pone(fondo, "rama", 236, 78, 150)
    fondo.alpha_composite(icono("tijeras"))
    listo("tijeras", fondo)


def main():
    with ProcessPoolExecutor() as ex:
        for n in ex.map(hoja, sorted(glob.glob(os.path.join(sys.argv[1], "*_*.*")))):
            print(n, end=" ", flush=True)
        list(ex.map(arma, [os.path.basename(os.path.dirname(p))
                           for p in glob.glob(os.path.join(OUT, "*", "flor.png"))]))
    print()


if __name__ == "__main__":
    main()
