---
name: 2026-wrapped
description: Kişinin kendi fotoğraflarından dikey bir yıl özeti videosu yapar. Her fotoğraf bir sonraki fotoğrafın içinde, bir ekranda, aynada, kâğıtta ya da tişörtte çıkar ve kamera ritimle geriye sıçrar. "2026 wrapped", "yılımı özetle", "iç içe fotoğraf videosu", "fotoğraflarımdan Reel" gibi isteklerde kullan.
---

# 2026 Wrapped

Kişi yılından 6-12 fotoğraf verir. Sen fotoğrafları birbirinin içine yerleştirir, 9:16 sessiz bir MP4 teslim edersin.
Yerleştirmeyi `wrapped.py` yapar; yapay zekâyla görsel üretilmez, yüzler değiştirilmez. Kişiyle Türkçe ve sade konuş, dosya ve kod ayrıntısı anlatma.

## Hazırlık

Komutları bu klasörün tam yoluyla çalıştır. Bir kez kur:

```
python3 -m pip install opencv-python-headless numpy pillow pillow-heif imageio-ffmpeg
```

Windows'ta `python3` yerine `python -X utf8` yaz. Sistem "externally managed" hatası verirse bir venv aç ve oraya kur.
Kurulumu `ornek/plan.json` ile `video` komutunu çalıştırarak sınayabilirsin (5,5 sn'lik video çıkmalı).
Fotoğraflar sohbette yalnızca görüntü olarak duruyor ve dosya olarak bulunmuyorsa kişiden dosya olarak tekrar eklemesini iste.

## Çalışma sırası

**1. Tanı.** Her fotoğrafı tek tek aç. İki şeyi not et: kimin yüzü nerede, ve karede başka bir fotoğrafın durabileceği düz bir yer var mı.
Uygun yerler: açık ya da kapalı ekran, ayna, pencere, gözlük camı, çerçeve, afiş, kitap sayfası, baskılı tişört, masadaki kâğıt.
Yandan görünen ekranı ve bomboş duvarı kullanma, yapıştırılmış gibi durur. Yer bulamadığın fotoğrafı açılışa koymayı dene; olmuyorsa kişiye söyle.

**2. Sırala.** Açılış: yüzün en net ve en canlı olduğu kare (buna yüzey gerekmez). Kapanış: en ferah kare.
Her fotoğrafın ayını belirle: önce dosyadaki çekim tarihine bak, yoksa kişiye sor. Ay uydurma, bilinmiyorsa etiketi koyma.
Aradakileri aylara göre diz; ay sırası güzel durmuyorsa benzer renkleri yan yana getir.
Sırayı kişiye kısa bir liste olarak göster ("Mart'taki konser → Haziran'daki laptop ekranında") ve onayını al.

**3. Köşeleri bul.** `plan.json` yaz. `izgara` çıktısından dört köşeyi oku, `yakin` ile bak: solda çizdiğin çerçeve, sağda sonuç.
Fotoğraf yüzeyden taşmayana kadar düzelt. Çoğu yüzey iki üç deneme ister, atlama.

**4. Göster.** `kare` ile bütün fotoğrafları yan yana çıkar, kişiye göster, düzeltmelerini al.

**5. Teslim et.** `video` çalıştır. Videodan birkaç ara kare çıkarıp kendin bak, sonra dosyayı ver.
Claude sohbetinde dosyayı indirilebilir çıktı klasörüne koy. Kişiye şarkıyı paylaşırken Instagram'da ekleyeceğini söyle.

## plan.json

`ornek/plan.json` çalışan bir örnektir. `src` yolları plan dosyasının yanından okunur.

| Genel alan | Anlamı |
| --- | --- |
| `boyut` | `9:16`, `4:5` ya da `1:1` |
| `renk` | `dogal`, `flas` (gece fotoğrafları), `acik` (gündüz, yumuşak) |
| `baslik` | Açılıştaki yazı: `["2026", "Wrapped"]`. Kişi başka bir şey istemezse bunu koy |
| `baslik_y` | Başlığın üstten yüzdesi (9). Yüze gelirse değiştir, 9-45 arasında kal |
| `ay_yer` | Ay etiketinin yeri, soldan ve üstten % (`[7, 62]`). Fotoğrafın içine de yazılabilir |
| `bpm`, `vurus` | Şarkının temposu ve kaç vuruşta bir yeni fotoğraf geldiği. 120 ve 2: saniyede bir |
| `adim`, `adim_kare` | Geriye sıçrama sayısı (5) ve her birinin süresi (3 kare) |
| `son_bekle` | Son fotoğrafta durulan saniye |
| `muzik`, `muzik_bas` | Kişinin verdiği ses dosyası ve başlangıç saniyesi; ayrıca sesli kopya çıkar |

| Fotoğraf alanı | Anlamı |
| --- | --- |
| `yuzey` | Dört köşe, kesilmiş karenin yüzdesi. İçerideki fotoğrafın sol üst, sağ üst, sağ alt, sol alt köşesi |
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

- "Taşıyor / kayık": `yuzey` köşeleri. "Yüzüm görünmüyor": `ic_odak`. "Hızlı / yavaş": `bpm` ya da `vurus`.
- "Yapıştırma gibi": ekranda `cam`, kâğıt ve kumaşta `baski` değerini artır.
- "Yazı yüzüme gelmiş": `baslik_y` ya da `ay_yer`.
- "Parmağımın üstüne gelmiş": `ortu` ekle.

Fotoğraflar özeldir: yalnızca kişinin verdiklerini kullan, hiçbir yere yükleme. İnternetten şarkı indirme.
