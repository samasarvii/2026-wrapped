---
name: 2026-kutular
description: Kişinin kendi fotoğraflarından 6 kutulu yıl özeti videosu yapar. Fotoğraflar hızla akar, küçülür ve ocak-şubattan kasım-aralığa altı küçük kutuya yerleşir. "6 kutulu yıl özeti", "kutulu video", "2026 kutular", "fotoğraflarım aylara yerleşsin", "photo dump videosu" gibi isteklerde kullan.
---

# 2026 Kutular

Kişi yılından fotoğraf verir, sen dikey 9:16, sessiz, yaklaşık 10 saniyelik bir MP4 teslim edersin.
Her kutuda fotoğraflar saniyede 12 tane akar: ortada tam genişlikte başlar, küçülerek yerine oturur, **son fotoğraf kutuda kalır**.
Videoyu `kutular.py` yapar. Yapay zekâyla görsel üretme, yüzleri değiştirme. Kişiyle Türkçe ve sade konuş, dosya ve kod ayrıntısı anlatma.

## Hazırlık

Komutları bu klasörün tam yoluyla çalıştır. Bir kez kur:

```
python3 -m pip install pillow pillow-heif imageio-ffmpeg
```

Windows'ta `python3` yerine `python -X utf8` yaz. Sistem "externally managed" hatası verirse bir venv aç ve oraya kur.
Kurulumu `video ornek/plan.json` ile sına (yaklaşık 10 saniyelik video çıkmalı).
Zip geldiyse yeni bir klasöre aç. Fotoğraflar sohbette yalnızca görüntü olarak duruyor, dosya olarak bulunmuyorsa kişiden dosya olarak tekrar eklemesini iste.

## Soru sorma, videoyu ver

**Video bitene kadar durma.** Ay, sıra, kadraj ve kalan fotoğraf için onay isteme; kararı sen ver, kontrolü sen yap. Kişi beğenmediği yeri videoyu görünce söyler.
Yalnızca video hiç yapılamıyorsa dur: fotoğraf dosya olarak gelmemişse ya da kurulum çalışmıyorsa.
En iyi sonuç kutu başına 3 fotoğrafla çıkar (18). Azsa da yap, en az 6 olsun; daha çok fotoğrafla akışın güzelleşeceğini sonda söyle. 6'dan azsa kutu sayısını fotoğraf sayısına indir.

## Çalışma sırası

**1. Tanı.** `tablo` ile hepsini tek resimde gör; varsa çekim tarihini de yazar. Sonra her fotoğrafta yüzün nerede olduğuna bak.

```
python3 kutular.py tablo foto_klasoru --cikti tablo.jpg
```

**2. Kutulara böl.** İlk uyan kuralı kullan:
1. Kişi ayları yazdıysa ona uy.
2. Çekim tarihi olanları kendi ayına koy.
3. Tarihi olmayanları kişinin attığı sıraya göre böl: ilkler ocak-şubat, sonlar kasım-aralık. Attığı sıra belli değilse dosya adı sırasını al.

**Hepsinin** tarihi görünüyor ve tarihler bazı kutuları boş bırakıyorsa fotoğrafı yanlış aya koyma. O zaman ay yerine konu yaz (`"coffee"`, `"friends"`, `"mirror"`) ve bunu sonda söyle.
Hangi ayları tahmin ettiğini sonda bir cümleyle belirt.

**3. Sırala.** Her kutunun **son fotoğrafı ekranda kalır**: net, yüzü görünen, kendini tek başına anlatan kareyi sona koy. Bulanık ya da çok yakın yüzü ortaya koy. Altı kalan fotoğraf birbirine benzemesin.
Aynı fotoğrafı iki kez kullanma. Birbirinin aynısı olan fotoğraflar akışta iyidir, arka arkaya koy.

**4. `plan.json` yaz** ve `kontrol` ile bak: solda videoya giren bütün kareler, sağda videonun son hali.

```
python3 kutular.py kontrol plan.json --cikti kareler.jpg
```

Kareler yatay 4:3 kesilir, dikey fotoğrafın üstü ve altı gider. **Yüz, saç ve çene kesiliyorsa `odak` ver** ve tekrar bak. Fotoğraf ilk karede biraz daha yakındır, son karesinde tam yerine gelir; çok yakın selfie'de bu da çeneyi kesiyorsa `"kare": 2` yaz. Kişi karede çok küçük duruyorsa `yakin` 1.2-1.6 ver. Birkaç deneme normaldir. Bütün UYARI'ları oku; "tek foto" uyarısı fotoğraf azsa kalabilir.

**5. Teslim et.**

```
python3 kutular.py video plan.json
```

Claude sohbetinde dosyayı indirilebilir çıktı klasörüne koy. Yanına 2-3 cümle yaz: hangi ayları tahmin ettin, yerini değiştirmek istediği fotoğrafı söyleyebilir, video sessiz ve şarkıyı paylaşırken Instagram'da ekler.

## plan.json

`ornek/plan.json` çalışan bir örnektir. Dosya yolları planın yanından okunur.

```
{"cikti": "2026-kutular.mp4",
 "baslik": ["my year", "2026", "wrapped"],
 "kutular": [
  {"ad": "january - february", "kisa": "jan - feb", "fotolar": ["1.jpg", {"src": "2.jpg", "odak": [50, 30]}, "3.mov"]}
 ]}
```

| Genel alan | Anlamı |
| --- | --- |
| `baslik` | Üstteki üç küçük yazı: sol, orta, sağ. Boş bırakmak için `""` |
| `zemin`, `yazi` | Renkler. Hazırı koyu gri `#252321` ve kırık beyaz `#E6E3DF` |
| `kare` | Videodaki toplam kare, hazırı 96. Azalırsa video kısalır |
| `son_bekle` | Sonda durulan saniye, hazırı 1.2 |

| Kutu alanı | Anlamı |
| --- | --- |
| `ad` | Kutunun üstünde kalan yazı. Kişi isterse Türkçe |
| `kisa` | Akan fotoğrafın ortasındaki kısa yazı. Yüzün üstünde istemiyorsa `""` |
| `fotolar` | Akış sırası, sonuncusu kalır |

| Fotoğraf alanı | Anlamı |
| --- | --- |
| `odak` | Kesimin ortası, soldan ve üstten %. Hazırı `[50, 42]`. Yüz yukarıdaysa ikinci sayıyı küçült |
| `yakin` | 1'den büyükse daha yakın keser |
| `kare` | Bu fotoğraf kaç kare sürsün. Yazmazsan kutunun kareleri paylaştırılır |
| `bas`, `sure` | Videoda kaçıncı saniyeden başlasın, kaç saniyesi kullanılsın |

iPhone Live Photo'nun `.mov` dosyası en iyi malzemedir: içinden peş peşe gerçek kareler alınır. Aynı anın hem fotoğrafı hem videosu varsa videoyu kullan.

## Kişi düzeltme isterse

- "Yüzüm kesilmiş": `odak`. "Bu foto kalsın": o fotoğrafı kutunun sonuna al.
- "Yanlış ayda": fotoğrafı doğru kutuya taşı. "Çok hızlı": `kare` değerini 130 yap.
- "Türkçe olsun": `ad` ve `kisa` yazılarını değiştir. "Renk değişsin": `zemin` ve `yazi`.

Fotoğraflar özeldir: yalnızca kişinin verdiklerini kullan, hiçbir yere yükleme. İnternetten şarkı indirme.
