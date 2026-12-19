"""2026 Wrapped: her fotograf bir sonraki fotografin icindeki bir yuzeyde cikar.

  python wrapped.py tablo  foto1.jpg foto2.jpg --cikti tablo.jpg   numarali fotograf tablosu
  python wrapped.py izgara plan.json 3 --cikti g.jpg               3. foto, kesilmis, %5 izgara
  python wrapped.py yakin  plan.json 3 --cikti y.jpg               yuzeyin koseleri, buyuk
  python wrapped.py kare   plan.json --cikti kareler.jpg           butun fotolar yan yana
  python wrapped.py video  plan.json                               son video

Kurulum: python -m pip install opencv-python-headless numpy pillow pillow-heif imageio-ffmpeg
plan.json alanlari SKILL.md icinde.
"""
import argparse, json, os, shutil, subprocess, sys
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

BOYUT = {"9:16": (1080, 1920), "4:5": (1080, 1350), "1:1": (1080, 1080), "3:4": (1080, 1440), "4:3": (1440, 1080),
         "16:9": (1920, 1080)}
ANI = 0.4  # ic foto ilk adimda ekranin bundan azini kapliyorsa gecis yumusatilir

def ffmpeg_bul():
    """Bilgisayardaki ffmpeg, yoksa imageio-ffmpeg paketinin getirdigi."""
    yol = shutil.which("ffmpeg")
    if yol:
        return yol
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError:
        sys.exit("ffmpeg yok: python -m pip install imageio-ffmpeg")


KAT = 2  # kenarlar yumusak olsun diye 2 kat buyuk cizip kucultuyoruz


def foto_ac(yol):
    if yol.lower().endswith((".heic", ".heif")):
        try:
            import pillow_heif
        except ImportError:
            sys.exit("HEIC icin: pip install pillow-heif  (ya da fotografi JPG olarak ver)")
        pillow_heif.register_heif_opener()
    im = ImageOps.exif_transpose(Image.open(yol)).convert("RGB")
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)


def yaz(yol, im):
    """cv2.imwrite Windows'ta Turkce harfli yollarda sessizce basarisiz olur."""
    ok, veri = cv2.imencode(os.path.splitext(yol)[1] or ".jpg", im)
    if not ok:
        sys.exit("yazilamadi: " + yol)
    veri.tofile(yol)
    print(yol)


def kes(im, oran, odak, yakin=1.0):
    """Cerceve oranina kes. odak = kalmasi istenen nokta (%), yakin > 1 daha siki keser."""
    h, w = im.shape[:2]
    cw, ch = (w, w / oran) if w / h < oran else (h * oran, h)
    cw, ch = cw / yakin, ch / yakin
    x = min(max(odak[0] / 100 * w - cw / 2, 0), w - cw)
    y = min(max(odak[1] / 100 * h - ch / 2, 0), h - ch)
    return im[int(y):int(round(y + ch)), int(x):int(round(x + cw))]


def kavis_maske(w, h, kavis):
    """Yuvarlak koseli dikdortgen; kavis = kisa kenarin yuzdesi, 100 = tam oval."""
    m = np.zeros((h, w), np.uint8)
    if kavis >= 100:
        cv2.ellipse(m, (w // 2, h // 2), (w // 2 - 1, h // 2 - 1), 0, 0, 360, 255, -1, cv2.LINE_AA)
        return m
    r = int(min(w, h) * kavis / 200)
    cv2.rectangle(m, (r, 0), (w - r - 1, h - 1), 255, -1)
    cv2.rectangle(m, (0, r), (w - 1, h - r - 1), 255, -1)
    for x in (r, w - r - 1):
        for y in (r, h - r - 1):
            cv2.circle(m, (x, y), r, 255, -1, cv2.LINE_AA)
    return m


def video_ac(yol, kes_, bas=0.0, en_cok=6.0):
    """Kisa videoyu saniyede 30 kesilmis kare olarak al (bellek icin jpg halinde)."""
    v = cv2.VideoCapture(yol)
    fps = v.get(cv2.CAP_PROP_FPS) or 30
    cikan, k = [], 0
    while len(cikan) < en_cok * 30:
        ok, im = v.read()
        if not ok:
            break
        while k / fps >= bas + len(cikan) / 30 and len(cikan) < en_cok * 30:
            im_ = kes_(im)
            if im_.shape[0] > 1920:
                o = 1920 / im_.shape[0]
                im_ = cv2.resize(im_, None, fx=o, fy=o, interpolation=cv2.INTER_AREA)
            cikan.append(cv2.imencode(".jpg", im_, [cv2.IMWRITE_JPEG_QUALITY, 96])[1])
        k += 1
    if not cikan:
        sys.exit(f"{yol}: video acilamadi")
    return cikan


class Sahne:
    def __init__(self, f, kok, oran, ilk):
        self.ad = f["src"]
        yol, kes_ = os.path.join(kok, f["src"]), lambda x: kes(x, oran, f.get("odak", [50, 50]), f.get("yakin", 1.0))
        self.video, self.ay_kat = None, None
        if yol.lower().endswith((".mp4", ".mov", ".m4v", ".webm")):
            self.video = video_ac(yol, kes_, f.get("video_bas", 0.0))
            im = cv2.imdecode(self.video[0], 1)
        else:
            im = kes_(foto_ac(yol))
        k = 3200 / im.shape[0]
        self.im = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA) if k < 1 else im
        self.h, self.w = self.im.shape[:2]
        self.q = None
        if ilk:
            return
        if "kart" in f:  # duz foto karti: merkez x, merkez y, genislik (%); orani videonunkiyle ayni
            kx, ky, en = f["kart"]
            f = {**f, "yuzey": [kx - en / 2, ky - en / 2, kx + en / 2, ky - en / 2,
                                kx + en / 2, ky + en / 2, kx - en / 2, ky + en / 2]}
        if "yuzey" not in f:
            sys.exit(f"{self.ad}: ilk foto disinda her fotoda 'kart' ya da 'yuzey' olmali")
        self.q = np.float32(f["yuzey"]).reshape(4, 2) * np.float32([self.w, self.h]) / 100
        if not cv2.isContourConvex(self.q.reshape(-1, 1, 2)) or cv2.contourArea(self.q, True) < 0:
            sys.exit(f"{self.ad}: koseler sirayla sol-ust, sag-ust, sag-alt, sol-alt olmali")
        kenar = lambda a, b: float(np.linalg.norm(self.q[a] - self.q[b]))
        self.qw, self.qh = (kenar(0, 1) + kenar(3, 2)) / 2, (kenar(0, 3) + kenar(1, 2)) / 2
        self.oran = f.get("oran") or self.qw / self.qh
        self.ic_odak = f.get("ic_odak", [50, 50])
        self.cam, self.baski, self.kavis = f.get("cam", 0.0), f.get("baski", 0.0), f.get("kavis", 0)
        # onde kalan seyler (parmak, sac, yaprak): bu cokgenlerin ici fotonun ustunde kalir
        self.ortu = None
        if f.get("ortu"):
            self.ortu = np.zeros((self.h, self.w), np.uint8)
            for c in f["ortu"]:
                n = np.float32(c).reshape(-1, 2) * np.float32([self.w, self.h]) / 100
                cv2.fillPoly(self.ortu, [np.int32(n)], 255, cv2.LINE_AA)
            self.ortu = cv2.GaussianBlur(self.ortu, (0, 0), self.h / 1600)
        # yuzeyin kendi isigi: cam -> yansima ustte kalir, baski -> kivrim ve golge fotoya gecer
        g = cv2.cvtColor(self.im, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
        ic = np.zeros_like(g, np.uint8)
        cv2.fillConvexPoly(ic, np.int32(self.q), 1)
        orta = float(np.median(g[ic > 0]))
        self.yansima = np.clip(g - orta, 0, 1)
        self.golge = np.clip(cv2.GaussianBlur(g, (0, 0), max(1, self.qw / 250)) / max(orta, 0.05), 0.35, 1.25)

    def oynat(self, n):
        """Video sahnesinde n. kareye gec (30 fps); bitince son karede kalir."""
        im = cv2.imdecode(self.video[min(n, len(self.video) - 1)], 1)
        if im.shape[:2] != (self.h, self.w):
            im = cv2.resize(im, (self.w, self.h), interpolation=cv2.INTER_CUBIC)
        if self.ay_kat:
            im = (im * (1 - self.ay_kat[0]) + self.ay_kat[1] * self.ay_kat[0]).astype(np.uint8)
        self.im = im

    def pencere(self, W, H):
        """Onceki karenin yuzeye sigan parcasi (W x H icinde): x0, y0, x1, y1."""
        w, h = (W, W / self.oran) if self.oran > W / H else (H * self.oran, H)
        x = min(max(self.ic_odak[0] / 100 * W - w / 2, 0), W - w)
        y = min(max(self.ic_odak[1] / 100 * H - h / 2, 0), H - h)
        return x, y, x + w, y + h


def kose(x0, y0, x1, y1):
    return np.float32([[x0, y0], [x1, y0], [x1, y1], [x0, y1]])


def ciz(sahneler, i, M, W, H, ucus=None):
    """i. sahneyi (foto pikseli -> ekran donusumu M) icindeki tum fotolarla W x H olarak ciz."""
    s = sahneler[i]
    kaynak, K = s.im, np.eye(3)
    # kucultmede titresim olmasin: kaynagi once yaklasik boyuta indir
    p = cv2.perspectiveTransform(kose(0, 0, s.w, s.h)[None], M)[0]
    olcek = np.sqrt(abs(cv2.contourArea(p)) / (s.w * s.h))
    if olcek < 0.7:
        k = max(olcek * 1.2, 8 / min(s.w, s.h))
        kaynak = cv2.resize(s.im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
        K = np.diag([s.w / kaynak.shape[1], s.h / kaynak.shape[0], 1.0])
    dis = cv2.warpPerspective(kaynak, M @ K, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT_101)
    if i == 0:
        return dis
    hedef = cv2.perspectiveTransform(s.q[None], M)[0]
    o, g = sahneler[i - 1], 1.0
    pen = s.pencere(o.w, o.h)
    if ucus is not None:  # foto tam ekrandan kuculerek yuzeye iner; g: 0 tam foto, 1 yuzeye oturmus
        yer, g = ucus
        N = cv2.getPerspectiveTransform(kose(*pen), np.float32(yer * (1 - g) + hedef * g))
        pen = [a * (1 - g) + b * g for a, b in zip((0, 0, o.w, o.h), pen)]
        hedef = cv2.perspectiveTransform(kose(*pen)[None], N)[0]
    x0, y0 = np.floor(hedef.min(0)).astype(int) - 2
    x1, y1 = np.ceil(hedef.max(0)).astype(int) + 2
    x0, y0, x1, y1 = max(x0, 0), max(y0, 0), min(x1, W), min(y1, H)
    if x1 - x0 < 2 or y1 - y0 < 2:
        return dis
    N = cv2.getPerspectiveTransform(kose(*pen), hedef - np.float32([x0, y0]))
    ic = ciz(sahneler, i - 1, N, x1 - x0, y1 - y0).astype(np.float32) / 255
    mw, mh = max(8, int(s.qw)), max(8, int(s.qh))
    olc = min(1.0, 2000 / max(mw, mh))
    mw, mh = int(mw * olc), int(mh * olc)
    mk = cv2.copyMakeBorder(kavis_maske(mw, mh, s.kavis), 2, 2, 2, 2, cv2.BORDER_CONSTANT, value=0)
    Mm = cv2.getPerspectiveTransform(kose(2, 2, mw + 2, mh + 2), hedef - np.float32([x0, y0]))
    a = cv2.warpPerspective(mk, Mm, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR).astype(np.float32)[..., None] / 255
    T = np.array([[1, 0, -x0], [0, 1, -y0], [0, 0, 1.0]]) @ M
    isik = lambda kat: cv2.warpPerspective(kat, T, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR,
                                           borderMode=cv2.BORDER_REPLICATE)[..., None]
    if s.ortu is not None:
        a = a * (1 - g * isik(s.ortu).astype(np.float32) / 255)
    if s.baski:
        ic = ic * (1 + g * s.baski * (isik(s.golge) - 1))
    if s.cam:
        ic = 1 - (1 - ic) * (1 - np.clip(g * s.cam * isik(s.yansima), 0, 1))
    alt = dis[y0:y1, x0:x1].astype(np.float32)
    dis[y0:y1, x0:x1] = np.clip(alt * (1 - a) + np.clip(ic, 0, 1) * 255 * a, 0, 255).astype(np.uint8)
    return dis


def iceride_tut(M, s, W, H):
    """Kamera fotonun disina bakmasin: gorunen alan tasiyorsa kaydir, gerekirse biraz yaklastir."""
    p = np.array([[0, 0, 1], [W, 0, 1], [W, H, 1], [0, H, 1]], float) @ np.linalg.inv(M).T
    if p[:, 2].min() * p[:, 2].max() <= 0:
        return M
    p = p[:, :2] / p[:, 2:]
    (x0, y0), (x1, y1) = p.min(0), p.max(0)
    k = min(1.0, s.w / (x1 - x0), s.h / (y1 - y0))
    ox, oy = (x0 + x1) / 2, (y0 + y1) / 2
    gx, gy = (x1 - x0) * k / 2, (y1 - y0) * k / 2
    nx, ny = min(max(ox, gx), s.w - gx), min(max(oy, gy), s.h - gy)
    return M @ np.linalg.inv(np.array([[k, 0, nx - k * ox], [0, k, ny - k * oy], [0, 0, 1.0]]))


def gorunum(sahneler, i, t, W, H):
    """i. fotoda kamera konumu ve icteki fotonun istenen yeri. t=0: ic foto onceki karedeki yerinde, t=1: foto i tam ekran."""
    s = sahneler[i]
    son = np.diag([W / s.w, H / s.h, 1.0])
    if t >= 1 or i == 0:
        return son, None
    bas = kose(*s.pencere(W, H))
    bit = cv2.perspectiveTransform(s.q[None], son)[0]
    r = np.sqrt(cv2.contourArea(bit) / cv2.contourArea(bas))
    r = min(r, 0.98)
    a = (1 - r ** t) / (1 - r)  # her adimda ayni oranda uzaklas
    yer = np.float32(bas * (1 - a) + bit * a)
    return iceride_tut(cv2.getPerspectiveTransform(s.q, yer), s, W, H), yer


def ani_mi(sahneler, i, W, H):
    """Dar ya da kenardaki yuzeyde ic foto ilk adimda ekranin ne kadarini kaplar? Azsa gecis kesme gibi gorunur."""
    M, yer = gorunum(sahneler, i, 0.118, W, H)
    if yer is None:
        return 1.0
    q = cv2.perspectiveTransform(sahneler[i].q[None], M)[0]
    return cv2.intersectConvexConvex(q, kose(0, 0, W, H))[0] / (W * H)


def renk(im, tarz, no):
    f = im.astype(np.float32) / 255
    h, w = f.shape[:2]
    if tarz == "flas":
        y, x = np.mgrid[0:h, 0:w].astype(np.float32)
        d = np.sqrt(((x - w / 2) / (w * 0.75)) ** 2 + ((y - h * 0.45) / (h * 0.62)) ** 2)
        f *= np.clip(1.16 - 0.38 * d ** 2, 0.6, 1.16)[..., None]
        f = np.clip(f, 0, 1)
        f = f * 0.45 + (f * f * (3 - 2 * f)) * 0.55
        f = np.clip(f.mean(2, keepdims=True) + (f - f.mean(2, keepdims=True)) * 1.12, 0, 1)
    elif tarz == "acik":
        f = np.clip(f, 0, 1) ** 0.86 * 0.95 + 0.035
        f = f.mean(2, keepdims=True) + (f - f.mean(2, keepdims=True)) * 0.94
    kum = {"flas": 0.022, "acik": 0.01}.get(tarz, 0.008)  # hafif kum farkli fotolari ayni filme baglar
    g = np.random.default_rng(no).normal(0, kum, (h, w, 1)).astype(np.float32)
    return np.clip((f + g) * 255, 0, 255).astype(np.uint8)


FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "font")
KREM, BORDO, ALTIN = (239, 239, 201), (100, 0, 23), (226, 184, 92)


def font(ad, boy):
    return ImageFont.truetype(os.path.join(FONT, ad + ".ttf"), int(boy))


def sigdir(d, yazi, ad, boy, en):
    """Yazi en'e sigana kadar kucult."""
    f = font(ad, boy)
    gen = d.textlength(yazi, font=f)
    return f if gen <= en else font(ad, boy * en / gen)


def ay_bas(s, f, plan, W, H):
    """Ayi fotonun kendisine yaz: foto kuculup gidince ay da onunla kuculur."""
    k = max(1.0, 1.5 * H / s.h)  # yazi keskin ciksin diye kucuk fotoyu buyut
    if k > 1:
        s.im = cv2.resize(s.im, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)
        if s.q is not None:
            s.q, s.qw, s.qh = s.q * np.float32([s.im.shape[1] / s.w, s.im.shape[0] / s.h]), s.qw * k, s.qh * k
            s.yansima, s.golge = (cv2.resize(x, (s.im.shape[1], s.im.shape[0])) for x in (s.yansima, s.golge))
            if s.ortu is not None:
                s.ortu = cv2.resize(s.ortu, (s.im.shape[1], s.im.shape[0]))
        s.h, s.w = s.im.shape[:2]
    # tam ekran dikeyde alt taraf Instagram yazilarinin altinda kalir, ay yukarida durur
    x, y = f.get("ay_yer") or plan.get("ay_yer") or ([5.5, 91] if W / H > 0.7 else [5.5, 66])
    fn, yer = font("Inter-Duz", s.w * 0.052), (s.w * x / 100, s.h * y / 100)
    golge, kat = Image.new("RGBA", (s.w, s.h), (0, 0, 0, 0)), Image.new("RGBA", (s.w, s.h), (0, 0, 0, 0))
    if s.q is not None:
        k = ImageDraw.Draw(kat).textbbox(yer, f["ay"], font=fn, anchor="lm")
        (x0, y0), (x1, y1) = s.q.min(0), s.q.max(0)
        if k[0] < x1 and k[2] > x0 and k[1] < y1 and k[3] > y0:
            print(f"UYARI {s.ad}: kart '{f['ay']}' yazisinin ustune geliyor; 'ay_yer' ya da 'kart' degistir")
    ImageDraw.Draw(golge).text(yer, f["ay"], font=fn, anchor="lm", fill=(0, 0, 0, 170))
    ImageDraw.Draw(kat).text(yer, f["ay"], font=fn, anchor="lm", fill=(255, 255, 255, 255))
    golge = golge.filter(ImageFilter.GaussianBlur(s.w * 0.008))
    golge.alpha_composite(kat)
    r = np.array(golge).astype(np.float32)
    a = r[..., 3:] / 255
    s.im = (s.im * (1 - a) + r[..., 2::-1] * a).astype(np.uint8)
    if s.video:
        s.ay_kat = (a, r[..., 2::-1])


def yazi_kati(plan, i, W, H):
    """i. fotonun ustune gelecek yazi (RGBA) ya da None. Acilista baslik, her fotoda ay etiketi."""
    f, baslik = plan["fotolar"][i], plan.get("baslik")
    if plan.get("yazi") == "yan":  # solda ve sagda ince, sabit yazi (ay fotonun icinde: ay_bas)
        p = list(baslik) if isinstance(baslik, list) else [baslik or ""]
        sol, sag = (p + [""])[:2]
        if not (sol or sag):
            return None
        kat, golge = Image.new("RGBA", (W, H), (0, 0, 0, 0)), Image.new("RGBA", (W, H), (0, 0, 0, 0))
        boy, y = W * (0.04 if W >= H else 0.045), H * plan.get("baslik_y", 50) / 100
        for x, m, yer in ((W * 0.055, sol, "lm"), (W * 0.945, sag, "rm")):
            fn = sigdir(ImageDraw.Draw(kat), m, "Inter-Duz", boy, W * 0.42) if m else None
            if m:
                ImageDraw.Draw(golge).text((x, y), m, font=fn, anchor=yer, fill=(0, 0, 0, 150))
                ImageDraw.Draw(kat).text((x, y), m, font=fn, anchor=yer, fill=(255, 255, 255, 255))
        golge = golge.filter(ImageFilter.GaussianBlur(boy * 0.16))
        golge.alpha_composite(kat)
        k = np.array(golge).astype(np.float32)
        return k[..., 2::-1], k[..., 3:] / 255
    if plan.get("yazi", "buyuk") == "kucuk":  # ortada sabit, kucuk daktilo yazisi; ay altinda
        satir = [s for s in (" ".join(baslik) if isinstance(baslik, list) else baslik, f.get("ay")) if s]
        if not satir:
            return None
        kat, golge = Image.new("RGBA", (W, H), (0, 0, 0, 0)), Image.new("RGBA", (W, H), (0, 0, 0, 0))
        boy = min(W, H) * 0.035
        for n, m in enumerate(satir):
            yer = (W / 2, H * plan.get("baslik_y", 50) / 100 + n * boy * 1.25)
            fn = sigdir(ImageDraw.Draw(kat), m, "CourierPrime-Bold", boy, W * 0.84)
            ImageDraw.Draw(golge).text(yer, m, font=fn, anchor="mm", fill=(0, 0, 0, 230), stroke_width=2,
                                       stroke_fill=(0, 0, 0, 230))
            ImageDraw.Draw(kat).text(yer, m, font=fn, anchor="mm", fill=(255, 255, 255, 255))
        golge = golge.filter(ImageFilter.GaussianBlur(boy * 0.12))
        golge.alpha_composite(kat)
        k = np.array(golge).astype(np.float32)
        return k[..., 2::-1], k[..., 3:] / 255
    if i:
        baslik = None
    if not baslik and not f.get("ay"):
        return None
    kat = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(kat)
    if baslik:  # iki satir: kalin krem + italik altin
        ust, alt = (list(baslik) + [""])[:2] if isinstance(baslik, list) else (baslik.split(" ", 1) + [""])[:2]
        y = plan.get("baslik_y", 9) / 100 * H
        fu, fa = sigdir(d, ust, "BodoniModa-Kalin", W * 0.33, W * 0.84), sigdir(d, alt or " ", "BodoniModa-Italik", W * 0.2, W * 0.8)
        ub = d.textbbox((W / 2, y), ust, font=fu, anchor="mt")
        satir = [(W / 2, y, ust, fu, KREM)]
        if alt:
            satir.append((W / 2, ub[3] + W * 0.035, alt, fa, ALTIN))
        son = d.textbbox(satir[-1][:2], satir[-1][2], font=satir[-1][3], anchor="mt")[3]
        # ustten asagi acilan koyuluk: yazi acik gokyuzunde de okunur, bant gibi durmaz
        yy = np.arange(H, dtype=np.float32)
        g = 135 * np.clip((son + W * 0.2 - yy) / (son + W * 0.2 - y), 0, 1) ** 1.2
        g = Image.fromarray(np.repeat(g[:, None], W, 1).astype(np.uint8))
        if not plan.get("cerceve"):  # siyah cercevede gerek yok
            kat.paste((50, 2, 14, 255), (0, 0), g)
        golge = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        for x, yy, m, fn, _ in satir:
            ImageDraw.Draw(golge).text((x, yy + W * 0.006), m, font=fn, anchor="mt", fill=(20, 0, 6, 200))
        kat.alpha_composite(golge.filter(ImageFilter.GaussianBlur(W * 0.01)))
        d = ImageDraw.Draw(kat)
        for x, yy, m, fn, renk_ in satir:
            d.text((x, yy), m, font=fn, anchor="mt", fill=renk_ + (255,))
    if f.get("ay"):  # krem kagit etiket, bordo yazi: her zeminde okunur
        ax, ay = f.get("ay_yer") or plan.get("ay_yer", [7, 62])
        fn = font("Archivo-Kalin", W * 0.062)
        x, y, p = ax / 100 * W, ay / 100 * H, W * 0.026
        x = min(x, W * 0.88 - d.textlength(f["ay"], font=fn) - 2 * p)  # sagda Instagram dugmeleri var
        kutu = (x, y, x + d.textlength(f["ay"], font=fn) + 2 * p, y + W * 0.098)
        golge = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(golge).rectangle((kutu[0], kutu[1] + 6, kutu[2], kutu[3] + 8), fill=(20, 0, 6, 130))
        kat.alpha_composite(golge.filter(ImageFilter.GaussianBlur(W * 0.01)))
        d = ImageDraw.Draw(kat)
        d.rectangle(kutu, fill=KREM + (255,))
        d.text((x + p, y + W * 0.049), f["ay"], font=fn, anchor="lm", fill=BORDO + (255,))
    k = np.array(kat).astype(np.float32)
    return k[..., 2::-1], k[..., 3:] / 255


def cercevele(im, plan):
    """Fotoyu siyah dikey karenin ortasina koy ('cerceve': '9:16')."""
    if not plan.get("cerceve"):
        return im
    W, H = BOYUT[plan["cerceve"]]
    h, w = im.shape[:2]
    k = np.zeros((H, W, 3), np.uint8)
    k[(H - h) // 2:(H - h) // 2 + h, (W - w) // 2:(W - w) // 2 + w] = im
    return k


def yaz_ustune(im, kat):
    return im if kat is None else (im * (1 - kat[1]) + kat[0] * kat[1]).astype(np.uint8)


def kare_ciz(sahneler, i, t, W, H, tarz, no=0):
    M, yer = gorunum(sahneler, i, t, W * KAT, H * KAT)
    ucus = None
    if yer is not None and ani_mi(sahneler, i, W, H) < ANI:
        g = min(1.0, t / 0.765)
        ucus = (yer, g * g * (3 - 2 * g))
    b = ciz(sahneler, i, M, W * KAT, H * KAT, ucus)
    return renk(cv2.resize(b, (W, H), interpolation=cv2.INTER_AREA), tarz, no)


def zaman(plan, n):
    """(foto, t, kare sayisi) listesi. Her fotonun oturdugu an vurusa denk gelir."""
    fps, adim, ak = plan.get("fps", 30), plan.get("adim", 5), plan.get("adim_kare", 3)
    vurus = 60 / plan.get("bpm", 120) * plan.get("vurus", 2)  # iki oturma arasi, saniye
    bekle = [f.get("bekle", 0) for f in plan["fotolar"]]
    if plan.get("hareket", "sicrama") == "akici":  # hic durmaz: yavas baslar, hizlanir, otururken yavaslar
        adim = plan.get("adim", 13)
        sinir, t = [(0, 1.0, 0.0)], plan.get("ilk_bekle", 0) + bekle[0]  # (foto, t, baslangic sn)
        for k in range(1, n):
            sinir += [(k, (1 - np.cos(np.pi * j / adim)) / 2, t + vurus * j / adim) for j in range(1, adim + 1)]
            t += vurus + bekle[k]
        son = sinir[-1][2] + plan.get("son_bekle", 1.0)
        bas = [round(x[2] * fps) for x in sinir] + [round(son * fps)]
        return fps, [(x[0], x[1], b - a) for x, a, b in zip(sinir, bas, bas[1:]) if b > a]
    if plan.get("hareket") == "film":  # hizli cikar, yumusak oturur, oturunca iki adim durur
        egri = [0.118, 0.271, 0.453, 0.629, 0.765, 0.859, 0.941, 1.0]
        aralik = vurus / 9
        sinir, t = [(0, 1.0, 0.0)], plan.get("ilk_bekle", aralik) + bekle[0]
        for k in range(1, n):
            sinir += [(k, e, t + aralik * j) for j, e in enumerate(egri)]
            t += vurus + bekle[k]
        bas = [round(x[2] * fps) for x in sinir] + [round((sinir[-1][2] + plan.get("son_bekle", 1.0)) * fps)]
        return fps, [(x[0], x[1], b - a) for x, a, b in zip(sinir, bas, bas[1:]) if b > a]
    inis, t = [], plan.get("ilk_bekle", vurus * (2 if plan.get("baslik") else 1))  # baslik okunsun
    for k in range(1, n):
        inis.append(round(t * fps))
        t += vurus + bekle[k]
    if n > 1 and (inis[0] <= adim * ak or vurus * fps <= adim * ak):
        sys.exit(f"Hareket ({adim * ak} kare) vuruslarin arasina sigmiyor: 'adim_kare' ya da 'adim' azalt")
    cizelge, simdi = [], 0
    for k in range(1, n):
        # son sicrama tam vurusta oturur; oncekiler onun onune dizilir
        ilk = inis[k - 1] - (adim - 1) * ak
        cizelge.append((k - 1, 1.0, ilk - simdi))
        cizelge += [(k, j / adim, ak) for j in range(1, adim)]
        simdi = inis[k - 1]
    cizelge.append((n - 1, 1.0, round(plan.get("son_bekle", 1.5) * fps)))
    return fps, cizelge


def yukle(yol):
    with open(yol, encoding="utf-8") as f:
        plan = json.load(f)
    kok = os.path.dirname(os.path.abspath(yol))
    for a, izin in (("hareket", ("film", "akici", "sicrama")), ("yazi", ("yan", "kucuk", "buyuk")),
                    ("renk", ("dogal", "flas", "acik"))):
        if plan.get(a) and plan[a] not in izin:
            sys.exit(f"'{a}' sunlardan biri olmali: {', '.join(izin)}")
    if plan.get("boyut") == "tam":  # fotolarin en az kesildigi oran; kenara hicbir sey eklenmez
        oranlar = []
        for f in plan["fotolar"]:
            f["tam"], y = True, os.path.join(kok, f["src"])
            im = cv2.VideoCapture(y).read()[1] if y.lower().endswith((".mp4", ".mov", ".m4v", ".webm")) else foto_ac(y)
            oranlar.append(im.shape[1] / im.shape[0] if im is not None else 0.75)
        kayip = lambda o, b: 1 - min(o * BOYUT[b][1] / BOYUT[b][0], BOYUT[b][0] / BOYUT[b][1] / o)
        plan["boyut"] = min(BOYUT, key=lambda b: sum(round(kayip(o, b), 2) for o in oranlar))
        plan.setdefault("kart_olsun", True)
        print("boyut:", plan["boyut"])
        for k, o in enumerate(oranlar):
            if kayip(o, plan["boyut"]) > 0.12:
                print(f"NOT {k + 1}. foto ({plan['fotolar'][k]['src']}) digerlerinden farkli boyutta, %{kayip(o, plan['boyut']) * 100:.0f} "
                      "kesiliyor; 'odak' ile yuzu ortala")
    for a in ("boyut", "cerceve"):
        if plan.get(a) and plan[a] not in BOYUT:
            sys.exit(f"'{a}' sunlardan biri olmali: {', '.join(BOYUT)}")
    W, H = BOYUT[plan.get("boyut", "9:16")]
    if plan.get("cerceve"):  # cerceveye sigacak kadar kucult, cift sayi
        k = min(BOYUT[plan["cerceve"]][0] / W, BOYUT[plan["cerceve"]][1] / H)
        W, H = int(W * k) // 2 * 2, int(H * k) // 2 * 2
    return plan, kok, W, H


def kesilen(s, W, H):
    """Icindeki foto belirgin kesilen ya da yamulan fotolar (kart hic kesmez)."""
    cikan = []
    for k, x in enumerate(s):
        if x.q is None:
            continue
        o = x.oran / (W / H)
        (ax, ay), (bx, by), (cx, cy), (dx, dy) = x.q
        egim = max(abs(ay - by) / x.qw, abs(cy - dy) / x.qw, abs(ax - dx) / x.qh, abs(bx - cx) / x.qh)
        if min(o, 1 / o) < 0.88 or egim > 0.08:
            cikan.append(k + 1)
    return cikan


def havada(plan, s, W, H):
    """Gercek bir yuzeye oturmayan fotolar: 'kart' ya da kart gibi dumduz dikdortgen 'yuzey'. Video sahneleri sayilmaz."""
    cikan = []
    for k, (x, f) in enumerate(zip(s, plan["fotolar"])):
        if x.q is None or x.video:
            continue
        (ax, ay), (bx, by), (cx, cy), (dx, dy) = x.q / [x.w, x.h]
        duz = max(abs(ay - by), abs(cy - dy), abs(ax - dx), abs(bx - cx)) < 0.004
        if "kart" in f or (duz and abs(x.qw / x.qh / (W / H) - 1) < 0.02):
            cikan.append(k + 1)
    return cikan


def sahnele(plan, kok, W, H):
    s = [Sahne(f, kok, W / H, k == 0) for k, f in enumerate(plan["fotolar"])]
    for k, x in enumerate(s):
        if x.h < H * 0.7:
            print(f"UYARI {k + 1}. foto ({x.ad}): kesilince {x.w}x{x.h}, tam ekranda yumusak durur")
        if x.q is None:
            continue
        if max(x.qw / x.w, x.qh / x.h) < 0.08:
            print(f"UYARI {k + 1}. foto: yuzey cok kucuk, ilk sicramada cevresi bulanik gorunur")
        p = x.q / [x.w, x.h]
        if np.ptp(p[:, 0]) > 0.85 or np.ptp(p[:, 1]) > 0.85:
            print(f"UYARI {k + 1}. foto: yuzey neredeyse butun kareyi kapliyor, kamera acilmaz; en cok %80 yap")
        if p.min() < 0 or p.max() > 1:
            print(f"UYARI {k + 1}. foto: yuzey karenin disina tasiyor; 'odak' ile kesimi kaydir")
    kartlar = havada(plan, s, W, H)
    if kartlar and not plan.get("kart_olsun"):
        print(f"UYARI {', '.join(map(str, kartlar))}. foto: icindeki foto havada duran duz bir kart. Gercek bir yuzey sec "
              "(tablo, cam, ekran, kapi paneli, duvar), gerekirse 'odak' ile kesimi kaydir. En cok 1 kart olabilir")
    if any(f.get("tam") for f in plan["fotolar"]) and kesilen(s, W, H):
        print(f"UYARI {', '.join(map(str, kesilen(s, W, H)))}. foto: icindeki foto kesiliyor ya da yamuk duruyor; 'kart' kullan")
    if plan.get("yazi") == "yan":
        by = plan.get("baslik_y", 50) / 100
        for k, x in enumerate(s):  # sabit yan yazi kucuk karenin ustune gelmesin
            if "kart" in plan["fotolar"][k] and x.qw / x.w < 0.3:
                (x0, y0), (x1, y1) = (x.q / [x.w, x.h]).min(0), (x.q / [x.w, x.h]).max(0)
                if y0 < by + 0.02 and y1 > by - 0.02 and (x0 < 0.24 or x1 > 0.76):
                    print(f"UYARI {k + 1}. foto: kare yandaki yazinin ustune geliyor; yukari ya da asagi al")
        for x, f in zip(s, plan["fotolar"]):
            if f.get("ay"):
                ay_bas(x, f, plan, W, H)
    return s


def izgara(im):
    k = 1600 / im.shape[0]
    im = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC)
    h, w = im.shape[:2]
    for p in range(0, 100, 5):
        kalin = p % 10 == 0
        for a, b in (((w * p // 100, 0), (w * p // 100, h)), ((0, h * p // 100), (w, h * p // 100))):
            cv2.line(im, a, b, (0, 255, 255) if kalin else (160, 160, 160), 1)
        if kalin:
            for yer in ((w * p // 100 + 2, 14), (2, h * p // 100 + 14)):
                cv2.putText(im, str(p), yer, 0, 0.5, (0, 0, 0), 3)
                cv2.putText(im, str(p), yer, 0, 0.5, (0, 255, 255), 1)
    return im


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # Windows konsolunda Turkce harfler
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser()
    ap.add_argument("is_", choices=["tablo", "izgara", "yakin", "kare", "video"])
    ap.add_argument("girdi", nargs="+")
    ap.add_argument("--cikti")
    a = ap.parse_args()

    if a.is_ == "tablo":
        hucre = []
        for n, y in enumerate(a.girdi, 1):
            im = foto_ac(y)
            k = min(300 / im.shape[1], 400 / im.shape[0])
            kk = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
            c = np.full((430, 310, 3), 245, np.uint8)
            c[:kk.shape[0], :kk.shape[1]] = kk
            cv2.putText(c, f"{n}  {im.shape[1]}x{im.shape[0]}", (4, 422), 0, 0.6, (0, 0, 0), 1, cv2.LINE_AA)
            hucre.append(c)
            print(n, y)
        while len(hucre) % 5:
            hucre.append(np.full((430, 310, 3), 245, np.uint8))
        return yaz(a.cikti or "tablo.jpg", np.vstack([np.hstack(hucre[k:k + 5]) for k in range(0, len(hucre), 5)]))

    plan, kok, W, H = yukle(a.girdi[0])
    tarz = plan.get("renk", "dogal")
    CW, CH = BOYUT[plan["cerceve"]] if plan.get("cerceve") else (W, H)  # cikan videonun boyutu
    if a.is_ == "izgara":
        f = plan["fotolar"][int(a.girdi[1]) - 1]
        im = kes(foto_ac(os.path.join(kok, f["src"])), W / H, f.get("odak", [50, 50]), f.get("yakin", 1.0))
        return yaz(a.cikti or "izgara.jpg", izgara(im))

    s = sahnele(plan, kok, W, H)
    if a.is_ == "yakin":
        x = s[int(a.girdi[1]) - 1]
        pay = 0.25 * max(x.qw, x.qh)
        x0, y0 = np.maximum(x.q.min(0) - pay, 0).astype(int)
        x1, y1 = np.minimum(x.q.max(0) + pay, [x.w, x.h]).astype(int)
        k = 1100 / max(x1 - x0, y1 - y0)
        ham = cv2.resize(x.im[y0:y1, x0:x1], None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)
        dolu = ciz(s, int(a.girdi[1]) - 1, np.diag([k, k, 1.0]) @ np.array([[1, 0, -x0], [0, 1, -y0], [0, 0, 1.0]]),
                   ham.shape[1], ham.shape[0])
        cv2.polylines(ham, [np.int32((x.q - [x0, y0]) * k)], True, (0, 0, 255), 1, cv2.LINE_AA)
        return yaz(a.cikti or "yakin.jpg", np.hstack([ham, dolu]))

    if a.is_ == "kare":
        ks = [cv2.resize(yaz_ustune(cercevele(kare_ciz(s, i, 1, W, H, tarz), plan), yazi_kati(plan, i, CW, CH)), None, fx=0.4, fy=0.4, interpolation=cv2.INTER_AREA)
              for i in range(len(s))]
        while len(ks) > 4 and len(ks) % 4:
            ks.append(np.zeros_like(ks[0]))
        return yaz(a.cikti or "kareler.jpg", np.vstack([np.hstack(ks[k:k + 4]) for k in range(0, len(ks), 4)]))

    if len(havada(plan, s, W, H)) > 1 and not plan.get("kart_olsun"):
        sys.exit("Video cikmadi: birden fazla foto gercek yuzeye oturmuyor (ustteki UYARI). Yerlerini degistir. "
                 "Kisi duz kart istediyse plana \"kart_olsun\": true yaz")
    fps, cizelge = zaman(plan, len(s))
    toplam = sum(c[2] for c in cizelge)
    cikti = a.cikti or os.path.join(kok, plan.get("cikti", "2026-wrapped.mp4"))
    ff = subprocess.Popen([ffmpeg_bul(), "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{CW}x{CH}",
                           "-r", str(fps), "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv",
                           "-c:v", "libx264", "-crf", "16", "-preset", "slow", "-pix_fmt", "yuv420p",
                           "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                           "-movflags", "+faststart", cikti], stdin=subprocess.PIPE)
    no = 0
    yazilar = [yazi_kati(plan, i, CW, CH) for i in range(len(s))]  # yeni ay, o fotoya sicrama baslayinca gelir
    akici = plan.get("hareket") in ("akici", "film")  # ay, gecisin ortasinda degisir
    gecen, basla = 0, {}
    for i, t, adet in cizelge:
        oynayan = []
        for k, x in enumerate(s[:i + 1]):  # video, kendi gecisi baslayinca oynar ve kuculurken de surer
            if x.video:
                b = basla.setdefault(k, gecen)
                if (gecen - b) * 30 / fps < len(x.video):
                    oynayan.append((x, b))
        if oynayan:
            for n in range(gecen, gecen + adet):
                for x, b in oynayan:
                    x.oynat(int((n - b) * 30 / fps))
                ff.stdin.write(yaz_ustune(cercevele(kare_ciz(s, i, t, W, H, tarz, no), plan),
                                          yazilar[i - 1 if akici and i and t < 0.5 else i]).tobytes())
            gecen, no = gecen + adet, no + 1
            continue
        gecen += adet
        im = yaz_ustune(cercevele(kare_ciz(s, i, t, W, H, tarz, no), plan), yazilar[i - 1 if akici and i and t < 0.5 else i]).tobytes()
        for _ in range(adet):
            ff.stdin.write(im)
        no += 1
    ff.stdin.close()
    if ff.wait():
        sys.exit("ffmpeg hata verdi")
    print(f"{cikti}  {toplam / fps:.2f} sn, {len(s)} foto, sessiz")
    if plan.get("muzik"):  # yalnizca lisansli dosya; link indirmez
        sesli = os.path.splitext(cikti)[0] + "-sesli.mp4"
        subprocess.run([ffmpeg_bul(), "-y", "-loglevel", "error", "-i", cikti, "-ss", str(plan.get("muzik_bas", 0)), "-i",
                        os.path.join(kok, plan["muzik"]), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac",
                        "-b:a", "192k", "-t", f"{toplam / fps:.3f}", sesli], check=True)
        print(sesli)


if __name__ == "__main__":
    main()
