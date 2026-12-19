---
name: 2026-wrapped
description: Kişinin kendi fotoğraflarından yıl özeti videosu yapar. Her fotoğraf bir sonraki fotoğrafın içindeki bir ekranda, aynada, tabloda, kapıda ya da duvarda çıkar ve kamera şarkının ritmiyle geriye doğru açılır. "2026 wrapped", "yılımı özetle", "iç içe fotoğraf videosu", "fotoğraflarımdan Reel" gibi isteklerde kullan.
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

> Hangisi olsun? **1)** Yatay 4:3 **2)** Tam ekran 9:16 **3)** 12 ay (12 fotoğraf ister)

1. **Yatay 4:3, aysız.** 6-12 fotoğraf: `"boyut":"4:3"`
2. **Tam ekran 9:16, aysız.** 6-12 fotoğraf: `"boyut":"9:16"`
3. **12 ay.** Her fotoğrafta ayının adı da yazar. Varsayılan boyut 4:3, isterse 9:16

Kişi "fotoğrafın tamamı görünsün, kesilmesin" derse `"boyut":"tam"` kullan: video fotoğrafların boyutunda olur (dikeyse 3:4) ve önceki fotoğraf %16-20 genişlikte düz `kart` olarak boş bir yere konur.
Fotoğrafın kenarına **hiçbir şey ekleme**: bulanık bant, siyah boşluk, çerçeve, renkli zemin, yapay zekâyla uzatma yok.

Cevap gelince **video bitene kadar durma**. Yerleşim, sıra, ay, kadraj, kareler ya da kurulum için onay isteme; kararı sen ver, kontrolü sen yap. Ara mesajların en çok bir cümle olsun. Kişi beğenmediği yeri videoyu görünce söyler.
Yalnızca video hiç yapılamıyorsa dur: fotoğraf dosya olarak gelmemişse, repo ya da kurulum çalışmıyorsa, 12 ay versiyonunda fotoğraf eksikse.
Altıdan az fotoğraf varsa da sormadan yap; daha çok fotoğrafla daha uzun olacağını sonda söyle.

**Şarkıyı sorma.** Kişi şarkı yazmadıysa Vintage Vuitton (earfzilla) ritmini kullan: `"bpm":126.5,"vurus":3`. Başka şarkı yazdıysa temposunu biliyorsan ona göre ayarla, her fotoğraf 1,2-1,5 saniye sürsün. Temposunu bilmiyorsan 126.5 ile yap ve bunu sonda söyle.

Üçünde de `"hareket":"film","yazi":"yan","baslik":["my 2026","wrapped"]`. Kişi kendiliğinden isterse başka boyut (`3:4`, `4:5`, `1:1`, `16:9`), siyah dikey çerçeve, başka yazı tarzı ya da Türkçe ay da olur.
Fotoğrafların çoğu dikeyse 4:3 kesimde baş ve ayak gidebilir. Kişi 4:3 seçtiyse yine 4:3 yap, `odak` ile yüzleri koru ve 9:16'nın da olabileceğini sonda söyle.

### 12 ay versiyonu

Ayları sorma: ilk fotoğraf ocak, sonuncusu aralık. Kişi ayları kendisi yazdıysa ona uy. Sırayı videoyla birlikte sonda yaz, yanlış varsa söylesin.
Fotoğraflara `"ay":"january"` gibi İngilizce ve küçük harfle yaz.
12'den az fotoğraf varsa bu videoyu yapma, ay atlama ve aynı fotoğrafı iki kez kullanma. Kaç fotoğraf eksik olduğunu söyle: "Bu versiyon için 12 fotoğraf lazım, 3 tane eksik. Hangi aylar eksikse onları at, ya da elindekilerle aysız versiyonu yapayım."
12'den fazla fotoğraf varsa birbirine en çok benzeyenleri çıkar ve hangilerini çıkardığını sonda söyle.

## Çalışma sırası

**1. Tanı.** Her fotoğrafı tek tek aç. İki şeyi not et: kimin yüzü nerede, ve karede başka bir fotoğrafın durabileceği bir yer var mı.
**Fotoğraf her zaman sahnedeki gerçek bir yüzeye oturur** (`yuzey`). Videonun bütün etkisi burada: önceki fotoğraf tabloda, camda, ekranda, kapıda gerçekten duruyormuş gibi görünmeli.
Havada duran, kenarları hiçbir şeye değmeyen küçük dikdörtgen koyma. `wrapped.py` bunu yakalar ve birden fazlaysa videoyu çıkarmaz.

Her fotoğraf için bu listeden aşağı in, ilk uyanı seç:
1. **Ekran, ayna, cam:** televizyon, laptop, telefon, sahnedeki dev ekran, ayna, pencerenin tek bir camı, vitrin, parlak metal kapı. `"cam": 0.1-0.45`. Yüz olan yerde 0.15'i geçme, parlama yüzde benek yapar.
2. **Çerçevesi olan yer:** duvardaki tablo, pano, kapı kanadının paneli, dolap kapağı, tabela, menü, kitap sayfası. Köşeleri çerçevenin **iç kenarına** tam oturt.
3. **Düz duvar:** tuğla, fayans, boyalı duvar, bahçe duvarı. Köşeleri tuğla ya da tavan çizgisinin eğimine uydur; duvar yandan görünüyorsa fotoğraf da yamuk olmalı. Düz duvarda `"baski": 0.7`; desenli, resimli ya da oymalı yüzeyde en çok 0.15, yoksa desen fotoğrafın içinden görünür.
4. **Küçük ama eğlenceli yer:** kulaklık, gözlük camı, arabanın koltuk başlığı, çanta, kupa.

Yer bulamadıysan:
- Önce **bütün** fotoğrafa bak, kesilmiş haline değil. Panel, tablo ya da duvar kesimin dışında kaldıysa `odak` ile kesimi ona doğru kaydır. Kişinin yüzü ve omuzları rahat görünsün, yüz karenin en altına ya da kenarına sıkışmasın. İkisi birden sığmıyorsa başka bir yüzey seç.
- Yüzey dikse dik, enineyse enine bir dört köşe çiz. Videonun oranına uydurma. Dar yüzeyde `ic_odak` ile yüzü görünür tut.
- Yüzeyi doldur: panelin ortasına küçük bir kare değil, panelin tamamı. Çoğu yüzey karenin %15-30'u kadar geniş olur; daha büyüğü yoksa %9-10'luk düzgün bir çerçeve de olur.
- Yüzeyin yüksekliği ve genişliği karenin %80'ini geçmesin, yoksa kameranın açılma hareketi kaybolur.
- Yüzey fotoğrafın kenarında kesiliyorsa köşeyi %100'de bitir, dışarı taşırma.

Örnekler: kapının önünde duran biri → yandaki kapı kanadının uzun paneli, baştan aşağı. Serada duran biri → yanındaki tuğla duvar, duvarın eğimiyle. Restoranda oturan biri → arkasındaki tablonun içi. Asansör aynası → metal kapı. `ornek/plan.json` de böyle.

Köşelerin içinde önde duran kol, saç, yaprak olmasın; varsa `ortu` ekle. Fotoğraf kişinin kolunun ya da bir lambanın arkasında kalınca en gerçekçi haline gelir. Hiçbir yüz kapanmasın ve ortadaki yazı içerideki yüzün üstüne gelmesin (yazılar soldan %5-23 ve %77-95'te, üstten %50'de; yüz oraya geliyorsa yüzeyi %47'de bitir ya da %53'ten başlat; olmazsa `baslik_y` değiştir, o bütün fotoğrafları etkiler). Çok yandan görünen ekranı kullanma.
**Düz kart** (`kart`) yalnızca video sahnesinde ve başka çare kalmayan en çok bir fotoğrafta olur.

**Kişi video da verdiyse** onu fotoğraf gibi sıraya koy: `"src": "konser.mp4"`. Video kendi sırası gelince oynar, küçülüp sonraki fotoğrafın içine girince de oynamaya devam eder, bitince son karesinde kalır. Sesi kullanılmaz.
- Tam ekrana oturması yaklaşık 1,4 saniye sürer. En hareketli anı bundan sonraya denk getir: `"video_bas"` videonun kaçıncı saniyesinden başlayacağıdır. En çok 6 saniyesi kullanılır.
- Kamera ve insanlar kıpırdadığı için videonun içindeki yüzeyler kayar. Önceki fotoğrafı orada yüzeye değil, gökyüzü gibi boş bir köşeye `kart` olarak koy ve video boyunca yüze gelmediğine bak.
- En çok bir iki video koy, gerisi fotoğraf kalsın. 12 ay versiyonunda video da bir ay sayılır.

**2. Sırala.** Fotoğrafları kişinin attığı sırada kullan, sırayı kendin değiştirme. Klasör verdiyse dosya adı sırasını al.
12 ay versiyonunda ilk fotoğraf ocak, sonuncu aralıktır. Kişi ayları kendisi söylerse fotoğrafları o aylara göre diz. Diğer versiyonlarda `ay` yazma.

**3. Yerleri işaretle.** `plan.json` yaz, her fotoğraf için yüzeyin dört köşesini ver. `izgara` çıktısından dört köşeyi oku, `yakin` ile bak: solda çizdiğin çerçeve, sağda sonuç.
Fotoğraf yüzeyden taşmayana kadar düzelt. Çoğu yüzey iki üç deneme ister, atlama.
Numara plandaki sıradır, 1'den başlar:

```
python3 wrapped.py izgara plan.json 3 --cikti izgara3.jpg
python3 wrapped.py yakin plan.json 3 --cikti yakin3.jpg
python3 wrapped.py kare plan.json --cikti kareler.jpg
python3 wrapped.py video plan.json
```

**4. Kendin kontrol et.** `kare` ile bütün fotoğrafları yan yana çıkar ve bak; kişiye gösterip onay bekleme. Yüz kapanmış mı, yazı bir yüzün üstünde mi, fotoğraf yüzeyden taşmış mı, havada duran kare var mı, dar yüzeyde yüz kesilmiş mi? Varsa düzelt, tekrar bak. "Yumuşak durur" dışındaki her UYARI'yı düzelt; o yalnızca fotoğrafın küçük olduğunu söyler.

**5. Teslim et.** `video` çalıştır. Videodan birkaç ara kare çıkarıp kendin bak, sonra dosyayı ver.
Claude sohbetinde dosyayı indirilebilir çıktı klasörüne koy. Yanına 2-3 cümle yaz: hangi fotoğraf nerede, beğenmediği yeri söyleyebilir. Kişiye şarkıyı paylaşırken Instagram'da ekleyeceğini söyle.

## plan.json

`ornek/plan.json` çalışan bir örnektir. `src` yolları plan dosyasının yanından okunur.

| Genel alan | Anlamı |
| --- | --- |
| `boyut` | `tam` (fotoğrafların en az kesildiği oranı kendisi seçer) ya da sabit oran: `9:16`, `4:5`, `3:4`, `1:1`, `4:3`, `16:9` |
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
| `kart` | Yalnızca video sahnesinde, gökyüzü gibi boş yere. Düz fotoğraf kartı: `[merkez x, merkez y, genişlik]`, kesilmiş karenin yüzdesi |
| `yuzey` | Gerçek yüzey, her fotoğrafta bunu kullan. Dört köşe, kesilmiş karenin yüzdesi. İçerideki fotoğrafın sol üst, sağ üst, sağ alt, sol alt köşesi |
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
