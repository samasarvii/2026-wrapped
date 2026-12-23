"""2026 Kutular: yilin fotograflari pes pese akar, kuculur ve alti kucuk kutuya yerlesir.

  python kutular.py tablo   foto_klasoru --cikti tablo.jpg    numarali tablo + varsa cekim tarihleri
  python kutular.py kontrol plan.json    --cikti kareler.jpg  videoya girecek butun kareler + son hali
  python kutular.py video   plan.json                         son video

Kurulum: python -m pip install pillow pillow-heif imageio-ffmpeg
plan.json alanlari SKILL.md icinde.
"""
import argparse, json, re, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps, ImageStat

FONT = Path(__file__).resolve().parent / "font"
W, H, SW, SH = 1080, 1920, 424, 318
SANIYEDE = 12  # saniyede kac foto gecer
YER = [(78, 420), (578, 420), (78, 900), (578, 900), (78, 1380), (578, 1380)]
VIDEO = {".mov", ".mp4", ".m4v", ".webm"}
FOTO = {".jpg", ".jpeg", ".png", ".webp", ".heic", ".heif"}


def ffmpeg():
    yol = shutil.which("ffmpeg")
    if yol:
        return yol
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError:
        sys.exit("ffmpeg yok: python -m pip install imageio-ffmpeg")


def ac(yol):
    if yol.suffix.lower() in (".heic", ".heif"):
        try:
            import pillow_heif
        except ImportError:
            sys.exit("HEIC icin: python -m pip install pillow-heif")
        pillow_heif.register_heif_opener()
    return Image.open(yol)


def bilgi(yol):
    """Videonun suresi ve cekim tarihi (ffprobe gerekmeden)."""
    r = subprocess.run([ffmpeg(), "-hide_banner", "-i", str(yol)], capture_output=True).stderr.decode("utf-8", "replace")
    s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", r)
    t = re.search(r"quicktime\.creationdate\s*: (\S+)", r) or re.search(r"creation_time\s*: (\S+)", r)
    return (int(s[1]) * 3600 + int(s[2]) * 60 + float(s[3]) if s else 0), (t[1][:10] if t else "")


def tarih(yol):
    if yol.suffix.lower() in VIDEO:
        return bilgi(yol)[1]
    e = ac(yol).getexif()
    t = e.get_ifd(0x8769).get(36867) or ""  # yalnizca cekim ani; dosya tarihi yaniltir
    return str(t)[:10].replace(":", "-")


def video_kareleri(yol, bas, uzun, n):
    """bas saniyesinden baslayip uzun saniyeye yayilan n kare; her birinin cevresindeki en net kareyi alir."""
    with tempfile.TemporaryDirectory() as k:
        subprocess.run([ffmpeg(), "-v", "error", "-ss", f"{bas:.3f}", "-t", f"{uzun:.3f}", "-i", str(yol), "-an",
                        "-vf", "fps=15,scale='if(gt(a,4/3),-2,1080)':'if(gt(a,4/3),810,-2)'", "-q:v", "2", str(Path(k) / "%04d.jpg")], check=True)
        L = [Image.open(p).convert("RGB") for p in sorted(Path(k).glob("*.jpg"))]
    if not L:
        sys.exit(f"videodan kare okunamadi: {yol}")
    net = [ImageStat.Stat(i.convert("L").resize((270, 270)).filter(ImageFilter.FIND_EDGES)).var[0] for i in L]
    out = []
    for i in range(n):
        o = round(i * (len(L) - 1) / max(n - 1, 1))
        out.append(L[max(range(max(o - 1, 0), min(o + 2, len(L))), key=lambda j: net[j])])
    return out


def kirp(im, odak, yakin=1.0):
    w, h = im.size
    k = min(w / 4, h / 3) / yakin
    cw, ch = 4 * k, 3 * k
    x = min(max(odak[0] / 100 * w - cw / 2, 0), w - cw)
    y = min(max(odak[1] / 100 * h - ch / 2, 0), h - ch)
    return im.resize((1080, 810), Image.LANCZOS, box=(x, y, x + cw, y + ch))


def kareler(f, n):
    """Bir foto ya da videodan n kare. Fotoda hafifce uzaklasir, son kare en genis halidir."""
    odak, yol = f.get("odak", [50, 42]), f["yol"]
    if yol.suffix.lower() in VIDEO:
        sure = bilgi(yol)[0]
        bas = f.get("bas", sure * .1)
        uzun = min(f.get("sure", 2.5), max(sure - bas - .1, .2))
        return [kirp(i, odak, f.get("yakin", 1)) for i in video_kareleri(yol, bas, uzun, n)]
    im = ImageOps.exif_transpose(ac(yol)).convert("RGB")
    adim = min(.03, .12 / max(n - 1, 1))
    return [kirp(im, odak, f.get("yakin", 1) * (1 + adim * i)) for i in range(n)][::-1]


def plan_oku(yol):
    yol = Path(yol).resolve()
    P = json.loads(yol.read_text(encoding="utf-8"))
    K = P["kutular"]
    if not 1 <= len(K) <= 6:
        sys.exit("kutu sayisi 1 ile 6 arasinda olmali")
    gorulen, uyari = {}, []
    hedef = max(6, round(P.get("kare", 96) / len(K)))
    for b, k in enumerate(K, 1):
        if not k.get("fotolar"):
            sys.exit(f"{b}. kutu ({k['ad']}) bos: ya foto koy ya kutuyu cikar")
        k["fotolar"] = [{"src": f} if isinstance(f, str) else dict(f) for f in k["fotolar"]]
        for f in k["fotolar"]:
            f["yol"] = (yol.parent / f["src"]).resolve()
            if not f["yol"].is_file():
                sys.exit(f"dosya yok: {f['src']}")
            if f["yol"] in gorulen:
                uyari.append(f"{f['src']} iki kez kullanilmis ({gorulen[f['yol']]}. ve {b}. kutu)")
            gorulen[f["yol"]] = b
        if len(k["fotolar"]) == 1:
            uyari.append(f"{b}. kutuda ({k['ad']}) tek foto var, orada akis az olur")
        # kareleri paylastir: video iki pay alir, her fotoya en az 1, videoya en az 3 kare
        pay = [2 if f["yol"].suffix.lower() in VIDEO else 1 for f in k["fotolar"]]
        kalan = hedef - sum(int(f.get("kare") or 0) for f in k["fotolar"])
        bolen = sum(p for f, p in zip(k["fotolar"], pay) if not f.get("kare"))
        for f, p in zip(k["fotolar"], pay):
            en_az, en_cok = (3, 14) if p == 2 else (1, 8)
            f["n"] = int(f.get("kare") or min(en_cok, max(en_az, round(kalan * p / max(bolen, 1)))))
        if sum(f["n"] for f in k["fotolar"]) < 2:
            k["fotolar"][0]["n"] = 2
    P["klasor"] = yol.parent
    return P, uyari


def sahneler(P):
    """(kare, kac kare surecegi) sirayla."""
    zemin_r, yazi_r = P.get("zemin", "#252321"), P.get("yazi", "#E6E3DF")
    mono = ImageFont.truetype(str(FONT / "JetBrainsMono-Ince.ttf"), 23)
    zemin = Image.new("RGB", (W, H), zemin_r)
    d = ImageDraw.Draw(zemin)
    b = (list(P.get("baslik", ["my year", "2026", "wrapped"])) + ["", "", ""])[:3]
    d.text((78, 252), b[0], font=mono, fill=yazi_r)
    d.text((450, 312), b[1], font=mono, fill=yazi_r, anchor="ma")
    d.text((1002, 276), b[2], font=mono, fill=yazi_r, anchor="ra")
    for (x, y), k in zip(YER, P["kutular"]):
        boy = 23
        while mono.getlength(k["ad"]) * boy / 23 > SW:
            boy -= 1
        d.text((x, y - 9), k["ad"], font=ImageFont.truetype(str(FONT / "JetBrainsMono-Ince.ttf"), boy), fill=yazi_r, anchor="ls")
    hepsi = [f for k in P["kutular"] for f in k["fotolar"]]
    with ThreadPoolExecutor(4) as hv:
        for f, r in zip(hepsi, hv.map(lambda f: kareler(f, f["n"]), hepsi)):
            f["im"] = r
    for (x, y), k in zip(YER, P["kutular"]):
        L = [i for f in k["fotolar"] for i in f["im"]]
        kisa = k.get("kisa", k["ad"])
        for i, im in enumerate(L):
            p = i / (len(L) - 1)
            w = round(W + (SW - W) * p)
            h = round(w * .75)
            cx, cy = W / 2 + (x + SW / 2 - W / 2) * p, H / 2 + (y + SH / 2 - H / 2) * p
            kare = zemin.copy()
            kare.paste(im.resize((w, h), Image.LANCZOS), (round(cx - w / 2), round(cy - h / 2)))
            if i < len(L) - 1:
                boy = round(66 * w / W)
                f = ImageFont.truetype(str(FONT / "Archivo-Ince.ttf"), boy)
                if f.getlength(kisa) > w * .9:
                    f = ImageFont.truetype(str(FONT / "Archivo-Ince.ttf"), int(boy * w * .9 / f.getlength(kisa)))
                ImageDraw.Draw(kare).text((cx, cy), kisa, font=f, fill="white", anchor="mm")
            yield kare, 1
        zemin.paste(L[-1].resize((SW, SH), Image.LANCZOS), (x, y))
        yield zemin.copy(), 2
    yield zemin.copy(), max(1, round(P.get("son_bekle", 1.2) * SANIYEDE))


def video(P):
    cikti = P["klasor"] / P.get("cikti", "2026-kutular.mp4")
    ff = subprocess.Popen([ffmpeg(), "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(SANIYEDE), "-i", "-",
                           "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-shortest", "-r", "60", "-c:v", "libx264", "-crf", "17", "-preset", "veryfast",
                           "-pix_fmt", "yuv420p", "-c:a", "aac", "-movflags", "+faststart", str(cikti)], stdin=subprocess.PIPE)
    n = 0
    for im, kac in sahneler(P):
        for _ in range(kac):
            ff.stdin.write(im.tobytes())
        n += kac
    ff.stdin.close()
    if ff.wait():
        sys.exit("ffmpeg hata verdi")
    print(f"{cikti}  {n / SANIYEDE:.1f} sn, sessiz")


def kontrol(P, cikti):
    son = [im for im, _ in sahneler(P)][-1]
    yazi = ImageFont.truetype(str(FONT / "JetBrainsMono-Ince.ttf"), 20)
    sut, satirlar = 8, []
    for k in P["kutular"]:
        L = [(f["src"], i) for f in k["fotolar"] for i in f["im"]]
        satirlar += [(k["ad"], L[i:i + sut]) for i in range(0, len(L), sut)]
    s = Image.new("RGB", (240 * sut + 560, max(206 * len(satirlar), 960)), "white")
    d = ImageDraw.Draw(s)
    for r, (ad, L) in enumerate(satirlar):
        for i, (src, im) in enumerate(L):
            s.paste(im.resize((238, 178), Image.LANCZOS), (i * 240, r * 206 + 26))
            d.text((i * 240 + 2, r * 206 + 2), Path(src).name[-18:], font=yazi, fill="black")
    s.paste(son.resize((540, 960), Image.LANCZOS), (240 * sut + 20, 0))
    s.save(cikti, quality=90)
    print(cikti, "| solda her kutunun kareleri sirayla, sagda videonun son hali")


def tablo(yollar, cikti):
    L = []
    for y in map(Path, yollar):
        L += sorted((p for p in y.rglob("*") if "__MACOSX" not in p.parts), key=lambda p: [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", str(p))]) if y.is_dir() else [y]
    L = [p for p in L if p.suffix.lower() in FOTO | VIDEO and not p.name.startswith("._")]
    # Live Photo: ayni adli foto ve video tek andir, video akis icin daha iyi
    vid = {p.with_suffix("") for p in L if p.suffix.lower() in VIDEO}
    L = [p for p in L if p.suffix.lower() in VIDEO or p.with_suffix("") not in vid]
    if not L:
        sys.exit("foto bulunamadi")
    s = Image.new("RGB", (6 * 250, 290 * ((len(L) + 5) // 6)), "white")
    f = ImageFont.truetype(str(FONT / "JetBrainsMono-Ince.ttf"), 19)
    for i, p in enumerate(L):
        v = p.suffix.lower() in VIDEO
        im = video_kareleri(p, bilgi(p)[0] / 2, .3, 1)[0] if v else ImageOps.exif_transpose(ac(p)).convert("RGB")
        t = tarih(p)
        x, y = i % 6 * 250, i // 6 * 290
        s.paste(ImageOps.pad(im, (246, 250), color="white"), (x, y + 28))
        ImageDraw.Draw(s).text((x + 4, y + 2), f"{i + 1}{' video' if v else ''} {t}", font=f, fill="black")
        print(f"{i + 1:3}  {t or 'tarih yok':10}  {'video' if v else 'foto '}  {p}")
    s.save(cikti, quality=88)
    print(cikti)


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("is_", metavar="tablo|kontrol|video", choices=["tablo", "kontrol", "video"])
    a.add_argument("girdi", nargs="+")
    a.add_argument("--cikti", default="kontrol.jpg")
    a = a.parse_args()
    if a.is_ == "tablo":
        tablo(a.girdi, a.cikti)
    else:
        P, uyari = plan_oku(a.girdi[0])
        for u in uyari:
            print("UYARI:", u)
        video(P) if a.is_ == "video" else kontrol(P, a.cikti)
