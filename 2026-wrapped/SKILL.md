---
name: 2026-wrapped
description: Kişinin kendi fotoğraflarından yıl özeti videosu yapar. Her fotoğraf bir sonraki fotoğrafın içinde küçük bir kart olarak ya da bir ekranda, aynada, kâğıtta çıkar ve kamera şarkının ritmiyle geriye doğru açılır. "2026 wrapped", "yılımı özetle", "iç içe fotoğraf videosu", "fotoğraflarımdan Reel" gibi isteklerde kullan.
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
Kurulumu `ornek/plan.json` ile `video` komutunu çalıştırarak sınayabilirsin (yaklaşık 7 sn'lik video çıkmalı).
Fotoğraflar sohbette yalnızca görüntü olarak duruyor ve dosya olarak bulunmuyorsa kişiden dosya olarak tekrar eklemesini iste.

## Önce sor

Fotoğraflara bakmadan önce şu dört soruyu **tek mesajda**, seçenekleriyle sor. Cevaplanmayanlarda ilk seçeneği kullan.

1. **Boyut?**
   a) Yatay fotoğraf, siyah dikey çerçeve içinde: `"boyut":"4:3","cerceve":"9:16"`
   b) Tam ekran dikey: `"boyut":"9:16"`
   c) Gönderi: `"4:5"`, kare `"1:1"`, yatay `"16:9"` ya da `"4:3"` (çerçevesiz)
2. **Yazı?**
   a) Ortada küçük "2026 wrapped": `"yazi":"kucuk"`
   b) Açılışta büyük başlık: `"yazi":"buyuk"`
   c) Kendi yazısı ya da hiç yazı yok (`baslik` yazma)
3. **Ay adları yazsın mı?** a) Evet b) Hayır
4. **Şarkı?**
   a) Vintage Vuitton (earfzilla): `"bpm":126.5,"vurus":2.5`
   b) Başka bir şarkı: adını ve biliyorsa temposunu (BPM) iste. Her fotoğraf 1-1,3 saniye sürecek `vurus` değerini seç

Fotoğrafların çoğu dikey çekilmişse 4:3 kesimde baş ve ayak gidebilir. Bunu söyle ve 9:16 ya da 3:4 öner.

## Çalışma sırası

**1. Tanı.** Her fotoğrafı tek tek aç. İki şeyi not et: kimin yüzü nerede, ve karede başka bir fotoğrafın durabileceği bir yer var mı.
En kolayı **düz kart** (`kart`): önceki fotoğrafı duvar, masa, koyu kıyafet gibi sakin bir yere küçük bir fotoğraf olarak koy. Genişliği %15-30, hiçbir yüzü kapatmasın. Her fotoğrafta çalışır.
Karede düz bir yüzey varsa onu da kullanabilirsin (`yuzey`): açık ya da kapalı ekran, ayna, pencere, gözlük camı, çerçeve, afiş, kitap sayfası, baskılı tişört, masadaki kâğıt.
Yandan görünen ekranı ve bomboş duvarı kullanma, yapıştırılmış gibi durur. Yer bulamadığın fotoğrafı açılışa koymayı dene; olmuyorsa kişiye söyle.

**2. Sırala.** Açılış: yüzün en net ve en canlı olduğu kare (buna yüzey gerekmez). Kapanış: en ferah kare.
Her fotoğrafın ayını belirle: önce dosyadaki çekim tarihine bak, yoksa kişiye sor. Ay uydurma, bilinmiyorsa etiketi koyma.
Aradakileri aylara göre diz; ay sırası güzel durmuyorsa benzer renkleri yan yana getir.
Sırayı kişiye kısa bir liste olarak göster ("Mart'taki konser → Haziran'daki laptop ekranında") ve onayını al.

**3. Yerleri işaretle.** `plan.json` yaz. Kart için merkezi ve genişliği, yüzey için dört köşeyi ver. `izgara` çıktısından dört köşeyi oku, `yakin` ile bak: solda çizdiğin çerçeve, sağda sonuç.
Fotoğraf yüzeyden taşmayana kadar düzelt. Çoğu yüzey iki üç deneme ister, atlama.

**4. Göster.** `kare` ile bütün fotoğrafları yan yana çıkar, kişiye göster, düzeltmelerini al.

**5. Teslim et.** `video` çalıştır. Videodan birkaç ara kare çıkarıp kendin bak, sonra dosyayı ver.
Claude sohbetinde dosyayı indirilebilir çıktı klasörüne koy. Kişiye şarkıyı paylaşırken Instagram'da ekleyeceğini söyle.

## plan.json

`ornek/plan.json` çalışan bir örnektir. `src` yolları plan dosyasının yanından okunur.

| Genel alan | Anlamı |
| --- | --- |
| `boyut` | Fotoğrafların oranı: `9:16`, `4:5`, `3:4`, `1:1`, `4:3`, `16:9` |
| `cerceve` | Verilirse fotoğraf bu boyutta siyah karenin ortasında durur (`9:16`) |
| `hareket` | `akici` (varsayılan seçimin bu olsun: hiç durmaz, yumuşak hızlanıp yavaşlar) ya da `sicrama` (sert sıçrar, durur) |
| `yazi` | `kucuk`: ortada sabit daktilo yazısı, ay altında. `buyuk`: açılışta büyük başlık, ay köşede etikette |
| `renk` | `dogal`, `flas` (gece fotoğrafları), `acik` (gündüz, yumuşak) |
| `baslik` | Küçük yazıda `"2026 wrapped"`, büyük başlıkta `["2026", "Wrapped"]` |
| `baslik_y` | Yazının üstten yüzdesi: küçükte 50, büyükte 9. Yüze gelirse değiştir |
| `ay_yer` | Büyük başlıkta ay etiketinin yeri, soldan ve üstten % (`[7, 62]`). Fotoğrafın içine de yazılabilir |
| `bpm`, `vurus` | Şarkının temposu ve kaç vuruşta bir yeni fotoğraf geldiği. 120 ve 2: saniyede bir |
| `adim` | Bir geçişteki adım sayısı: `akici` 13, `sicrama` 5. `sicrama`da `adim_kare` her adımın süresidir (3) |
| `son_bekle` | Son fotoğrafta durulan saniye |
| `muzik`, `muzik_bas` | Kişinin verdiği ses dosyası ve başlangıç saniyesi; ayrıca sesli kopya çıkar |

| Fotoğraf alanı | Anlamı |
| --- | --- |
| `kart` | Düz fotoğraf kartı: `[merkez x, merkez y, genişlik]`, kesilmiş karenin yüzdesi |
| `yuzey` | Kart yerine gerçek yüzey. Dört köşe, kesilmiş karenin yüzdesi. İçerideki fotoğrafın sol üst, sağ üst, sağ alt, sol alt köşesi |
| `ay` | Etikette yazacak ay: `"Mart"`. Yüzü ya da yüzeyi kapatıyorsa o fotoğrafa `ay_yer` ver |
| `odak`, `yakin` | Dikey kesimin ortası (%) ve sıkılığı. Değişirse köşeleri yeniden oku |
| `ic_odak` | Yüzeyde önceki fotoğrafın neresi görünsün. Yüzü buraya getir |
| `kavis` | Köşe yuvarlaklığı: telefon 15-25, yuvarlak ayna ya da gözlük camı 100 |
| `oran` | Çok yatık duran yüzeyin gerçek en/boy oranı (telefon 0.5) |
| `cam` | 0.3-0.7: ekranın ya da camın parlaması üstte kalır |
| `baski` | 0.7-0.9: kumaşın kıvrımı, kâğıdın gölgesi fotoğrafa geçer |
| `ortu` | Yüzeyin önündeki parmak, saç, yaprak. Çokgeni nesnenin içinden çiz |
| `bekle` | O fotoğrafta fazladan durulacak saniye |

## Kişi düzeltme isterse

- "Taşıyor / kayık": `kart` ya da `yuzey` değerleri. "Yüzüm görünmüyor": `ic_odak`. "Hızlı / yavaş": `bpm` ya da `vurus`.
- "Yapıştırma gibi": ekranda `cam`, kâğıt ve kumaşta `baski` değerini artır.
- "Yazı yüzüme gelmiş": `baslik_y` ya da `ay_yer`.
- "Parmağımın üstüne gelmiş": `ortu` ekle.

Fotoğraflar özeldir: yalnızca kişinin verdiklerini kullan, hiçbir yere yükleme. İnternetten şarkı indirme.
