---
name: 2026-wrapped
description: Kişinin kendi fotoğraflarından yıl özeti videosu yapar. Her fotoğraf bir sonraki fotoğrafın içinde küçük bir kare olarak durur ve kamera şarkının ritmiyle geriye doğru açılır. "2026 wrapped", "yılımı özetle", "iç içe fotoğraf videosu", "fotoğraflarımdan Reel" gibi isteklerde kullan.
---

# 2026 Wrapped

Kişi yılından 6-12 fotoğraf verir. Sen fotoğrafları birbirinin içine yerleştirir, istediği boyutta sessiz bir MP4 teslim edersin.
Yerleştirmeyi `wrapped.py` yapar; yapay zekâyla görsel üretilmez, yüzler değiştirilmez. Kişiyle Türkçe ve sade konuş, dosya ve kod ayrıntısı anlatma.

## Hazırlık

Komutları bu klasörün tam yoluyla çalıştır. Bir kez kur:

```
python3 -m pip install opencv-python-headless numpy pillow pillow-heif imageio-ffmpeg
```

Windows'ta `python3` yerine `python -X utf8` yaz. Sistem "externally managed" hatası verirse bir venv aç ve oraya kur.
Kurulumu `ornek/plan.json` ile `video` komutunu çalıştırarak sınayabilirsin (yaklaşık 8 sn'lik video çıkmalı).
Fotoğraflar sohbette yalnızca görüntü olarak duruyor ve dosya olarak bulunmuyorsa kişiden dosya olarak tekrar eklemesini iste.

## Tek soru sor, sonra videoyu ver

Kişi versiyonu zaten yazdıysa hiçbir şey sorma. Yazmadıysa kısa tek mesaj at, başka soru ekleme:

> Hangisi olsun? **1)** Fotoğrafın tamamı görünsün **2)** Tam ekran 9:16 (fotoğrafların yanları kesilir) **3)** 12 ay (12 fotoğraf ister)

1. **Fotoğrafın tamamı.** Video, fotoğrafların boyutunda olur (telefon fotoğrafında dikeyse 3:4, yataysa 4:3), kendisi seçer: `"boyut":"tam"`
2. **Tam ekran 9:16.** `"boyut":"9:16"`
3. **12 ay.** Her fotoğrafta ayının adı da yazar: `"boyut":"tam"`

Cevap gelince **video bitene kadar durma**. Yerleşim, sıra, ay, kadraj, kareler ya da kurulum için onay isteme; kararı sen ver, kontrolü sen yap. Ara mesajların en çok bir cümle olsun. Kişi beğenmediği yeri videoyu görünce söyler.
Yalnızca video hiç yapılamıyorsa dur: fotoğraf dosya olarak gelmemişse, repo ya da kurulum çalışmıyorsa, 12 ay versiyonunda fotoğraf eksikse.
Altıdan az fotoğraf varsa da sormadan yap; daha çok fotoğrafla daha uzun olacağını sonda söyle.

**Şarkıyı sorma.** Kişi şarkı yazmadıysa Vintage Vuitton (earfzilla) ritmini kullan: `"bpm":126.5,"vurus":3`. Başka şarkı yazdıysa temposunu biliyorsan ona göre ayarla, her fotoğraf 1,2-1,5 saniye sürsün. Temposunu bilmiyorsan 126.5 ile yap ve bunu sonda söyle.

Üçünde de `"hareket":"film","yazi":"yan","baslik":["my 2026","wrapped"]`. Kişi kendiliğinden isterse başka boyut (`3:4`, `4:5`, `1:1`, `16:9`), siyah dikey çerçeve, başka yazı tarzı ya da Türkçe ay da olur.

### 12 ay versiyonu

Ayları sorma: ilk fotoğraf ocak, sonuncusu aralık. Kişi ayları kendisi yazdıysa ona uy. Sırayı videoyla birlikte sonda yaz, yanlış varsa söylesin.
Fotoğraflara `"ay":"january"` gibi İngilizce ve küçük harfle yaz.
12'den az fotoğraf varsa bu videoyu yapma, ay atlama ve aynı fotoğrafı iki kez kullanma. Kaç fotoğraf eksik olduğunu söyle: "Bu versiyon için 12 fotoğraf lazım, 3 tane eksik. Hangi aylar eksikse onları at, ya da elindekilerle aysız versiyonu yapayım."
12'den fazla fotoğraf varsa birbirine en çok benzeyenleri çıkar ve hangilerini çıkardığını sonda söyle.

## Çalışma sırası

**1. Tanı.** Her fotoğrafı tek tek aç. İki şeyi not et: kimin yüzü nerede, ve karede başka bir fotoğrafın durabileceği bir yer var mı.
**Önceki fotoğraf, yeni fotoğrafın içinde küçük, dümdüz ve kesilmemiş bir kare olarak durur** (`kart`). Yamultma, eğme, dar bir yere sığdırmak için kesme.
- Genişlik %16-20; yükseklik yüzdesi de aynıdır (17 yazarsan merkezden her yana 8,5). Yalnızca boş bir dev ekranı dolduruyorsa daha büyük olabilir. Karenin içinde tam kalsın, kenardan en az %2 boşluk bırak.
- Yer seçimi: önce düz duvar, kapı paneli, tablo, ekran ya da pencere; yoksa gökyüzü, zemin, koyu bir boşluk. Arkasıyla aynı renkte olup kaybolmasın.
- Kimsenin yüzünü, elini ya da vücudunu kapatmasın; kişinin yanında boşta dursun.
- "my 2026" ve "wrapped" yazılarının üstüne gelmesin. Yazılar soldan %5-23 ve %77-95'te, üstten %50'dedir; kareyi üstüne ya da altına koy. Yazı birinin yüzüne geliyorsa `baslik_y` değiştir; bu bütün fotoğrafları etkiler, hepsine yeniden bak.
- Art arda fotoğraflarda hep aynı köşeye koyma.

Ayakta duran birinin tamamı, ayakları dahil görünsün. `boyut` `tam` iken `yakin` yazma; `odak` yalnızca NOT satırında adı geçen, diğerlerinden farklı boyuttaki fotoğrafa yazılır. Onda yüzleri kadrajda tut.
Fotoğrafın kenarına **hiçbir şey ekleme**: bulanık bant, siyah boşluk, çerçeve, renkli zemin, yapay zekâyla uzatma yok.
`yuzey` (dört köşeyle eğik yerleştirme) yalnızca kişi "ekranın içinde, gerçekten oradaymış gibi dursun" derse kullanılır.

**Kişi video da verdiyse** onu fotoğraf gibi sıraya koy: `"src": "konser.mp4"`. Video kendi sırası gelince oynar, küçülüp sonraki fotoğrafın içine girince de oynamaya devam eder, bitince son karesinde kalır. Sesi kullanılmaz.
- Tam ekrana oturması yaklaşık 1,4 saniye sürer. En hareketli anı bundan sonraya denk getir: `"video_bas"` videonun kaçıncı saniyesinden başlayacağıdır. En çok 6 saniyesi kullanılır.
- Kamera ve insanlar kıpırdadığı için videonun içindeki yüzeyler kayar. Önceki fotoğrafı gökyüzü gibi boş bir köşeye koy ve video boyunca yüze gelmediğine bak.
- En çok bir iki video koy, gerisi fotoğraf kalsın. 12 ay versiyonunda video da bir ay sayılır.

**2. Sırala.** Fotoğrafları kişinin attığı sırada kullan, sırayı kendin değiştirme. Klasör verdiyse dosya adı sırasını al.
12 ay versiyonunda ilk fotoğraf ocak, sonuncu aralıktır. Kişi ayları kendisi söylerse fotoğrafları o aylara göre diz. Diğer versiyonlarda `ay` yazma.

**3. Yerleri işaretle.** `plan.json` yaz. `izgara` çıktısından boş yeri oku, her fotoğraf için `kart` merkezini ve genişliğini ver. Numara plandaki sıradır, 1'den başlar.

```
python3 wrapped.py izgara plan.json 3 --cikti izgara3.jpg
python3 wrapped.py kare plan.json --cikti kareler.jpg
python3 wrapped.py video plan.json
```

**4. Kendin kontrol et.** `kare` ile bütün fotoğrafları yan yana çıkar ve bak; kişiye gösterip onay bekleme. Yüz kapanmış mı, yazı bir yüzün üstünde mi, içerideki fotoğraf kesilmiş ya da yamuk mu, kişinin başı ya da ayağı kesilmiş mi? Varsa düzelt, tekrar bak. "Yumuşak durur" dışındaki her UYARI'yı düzelt; o yalnızca fotoğrafın küçük olduğunu söyler.

**5. Teslim et.** `video` çalıştır. Videodan birkaç ara kare çıkarıp kendin bak, sonra dosyayı ver.
Claude sohbetinde dosyayı indirilebilir çıktı klasörüne koy. Yanına 2-3 cümle yaz: hangi fotoğraf nerede, beğenmediği yeri söyleyebilir. Kişiye şarkıyı paylaşırken Instagram'da ekleyeceğini söyle.

## plan.json

`ornek/plan.json` çalışan bir örnektir. `src` yolları plan dosyasının yanından okunur.

| Genel alan | Anlamı |
| --- | --- |
| `boyut` | `tam`: fotoğrafların en az kesildiği oranı kendisi seçer, kenara bir şey eklemez. Ya da sabit oran: `9:16`, `4:5`, `3:4`, `1:1`, `4:3`, `16:9` |
| `cerceve` | Verilirse fotoğraf bu boyutta siyah karenin ortasında durur (`9:16`) |
| `hareket` | `film` (bunu seç: hızlı çıkar, yumuşak oturur, kısa durur), `akici` (hiç durmaz) ya da `sicrama` (sert sıçrar) |
| `yazi` | `yan`: solda ve sağda ince sabit yazı. `kucuk`: ortada sabit daktilo yazısı, ay altında. `buyuk`: açılışta büyük başlık, ay köşede etikette |
| `renk` | `dogal`, `flas` (gece fotoğrafları), `acik` (gündüz, yumuşak) |
| `baslik` | Yan yazıda `["my 2026", "wrapped"]`, küçük yazıda `"2026 wrapped"`, büyük başlıkta `["2026", "Wrapped"]` |
| `baslik_y` | Yazının üstten yüzdesi: yan ve küçükte 50, büyükte 9. Yüze gelirse değiştir |
| `ay_yer` | Ayın yeri, soldan ve üstten % (`yan` yazıda `[5.5, 91]`, büyük başlıkta `[7, 62]`). Fotoğrafın içine de yazılabilir |
| `bpm`, `vurus` | Şarkının temposu ve kaç vuruşta bir yeni fotoğraf geldiği. 120 ve 2: saniyede bir |
| `adim` | Bir geçişteki adım sayısı: `akici` 13, `sicrama` 5 (`film`de sabittir). `sicrama`da `adim_kare` her adımın süresidir (3) |
| `son_bekle` | Son fotoğrafta durulan saniye |
| `muzik`, `muzik_bas` | Kişinin verdiği ses dosyası ve başlangıç saniyesi; ayrıca sesli kopya çıkar |

| Fotoğraf alanı | Anlamı |
| --- | --- |
| `kart` | İlk fotoğraf dışında hepsinde. Düz fotoğraf karesi: `[merkez x, merkez y, genişlik]`, kesilmiş karenin yüzdesi |
| `yuzey` | Yalnızca kişi isterse, `kart` yerine. Dört köşe, kesilmiş karenin yüzdesi. İçerideki fotoğrafın sol üst, sağ üst, sağ alt, sol alt köşesi |
| `ay` | Fotoğrafın ayı: `"march"`. `yan` yazıda fotoğrafın içine yazılır ve onunla birlikte küçülür; kart üstüne gelmesin. Yüzü ya da yüzeyi kapatıyorsa o fotoğrafa `ay_yer` ver |
| `odak`, `yakin` | Kesimin ortası (soldan ve üstten %) ve sıkılığı. Dikey fotoğraf 4:3 kesilirken yalnızca ikinci sayı işe yarar. Değişirse köşeleri yeniden oku |
| `ic_odak` | Yüzeyde önceki fotoğrafın neresi görünsün. Yüzü buraya getir |
| `kavis` | Köşe yuvarlaklığı: telefon 15-25, yuvarlak ayna ya da gözlük camı 100 |
| `oran` | Çok yatık duran yüzeyin gerçek en/boy oranı (telefon 0.5) |
| `cam` | 0.3-0.7: ekranın ya da camın parlaması üstte kalır |
| `baski` | 0.7-0.9: kumaşın kıvrımı, kâğıdın gölgesi fotoğrafa geçer |
| `ortu` | Yüzeyin önündeki parmak, saç, yaprak. Çokgen listesi, kesilmiş karenin yüzdesi: `[[x1,y1, x2,y2, x3,y3], ...]`. Çokgeni nesnenin içinden çiz |
| `video_bas` | `src` video ise (mp4, mov) kaçıncı saniyeden başlasın |
| `bekle` | O fotoğrafta fazladan durulacak saniye |

## Kişi düzeltme isterse

- "Taşıyor / kayık": `kart` ya da `yuzey` değerleri. "Yüzüm görünmüyor": `ic_odak`. "Hızlı / yavaş": `bpm` ya da `vurus`.
- "Yapıştırma gibi": ekranda `cam`, kâğıt ve kumaşta `baski` değerini artır.
- "Yazı yüzüme gelmiş": `baslik_y` ya da `ay_yer`.
- "Parmağımın üstüne gelmiş": `ortu` ekle.

Fotoğraflar özeldir: yalnızca kişinin verdiklerini kullan, hiçbir yere yükleme. İnternetten şarkı indirme.
