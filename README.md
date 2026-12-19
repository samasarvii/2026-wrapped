# 2026 Wrapped

<a href="https://github.com/samasarvii/2026-wrapped/raw/main/assets/ornek-4x3.mp4"><img src="assets/ornek.gif" width="62%" alt="4:3 örnek: örgü sahneler sırayla birbirinin içinden çıkıyor, solda my 2026, sağda wrapped yazıyor."></a>

**Fotoğrafın tamamı görünüyor.** [Videoyu indir](https://github.com/samasarvii/2026-wrapped/raw/main/assets/ornek-4x3.mp4)

**İstersen böyle, tam ekran 9:16:** [Videoyu indir](https://github.com/samasarvii/2026-wrapped/raw/main/assets/ornek-9x16.mp4)

<a href="https://github.com/samasarvii/2026-wrapped/raw/main/assets/ornek-9x16.mp4"><img src="assets/ornek-dikey.gif" width="36%" alt="9:16 örnek: kupa fotoğrafı daktilodaki kâğıtta, o laptop ekranında, o da telefon ekranında duruyor."></a>

**Yılından 6-12 fotoğraf seç, Claude onları birbirinin içinden çıkan bir videoya çevirsin.**

Her fotoğraf bir sonrakinin içinde küçük bir kare olarak duruyor. Kamera şarkının ritmiyle geriye açılıyor, yılın tek videoda akıyor. Fotoğrafların kendi fotoğrafların, yapay zekâ görsel üretmiyor.

## Üç versiyon var

1. **Fotoğrafın tamamı:** video fotoğraflarının boyutunda olur. Dikeyse 3:4, yataysa 4:3. 6-12 fotoğraf.
2. **Tam ekran 9:16:** ekranı doldurur ama fotoğrafların yanlarından kesilir. 6-12 fotoğraf.
3. **12 ay:** her fotoğrafta ayının adı yazar, january'den december'a. Bunun için **12 fotoğraf** gerekir. Ocaktan aralığa sırayla ekle, Claude ayları bu sıraya göre yazar.

Fotoğrafların arasına **1-2 kısa video** da koyabilirsin: konser, deniz, doğum günü. Sırası gelince canlı oynar, küçülünce de oynamaya devam eder.

## Kod bilmeden: Claude uygulaması

1. Claude'da kod çalıştırma özelliği açık olsun (Ayarlar içinde, yetenekler bölümünde).
2. Yeni bir sohbet aç, 6-12 fotoğrafını **dosya olarak** ekle.
3. Bunu yapıştır:

```
Ekteki fotoğraflarımdan 2026 Wrapped videomu yap. Her fotoğraf bir sonraki fotoğrafın içinden çıksın. Aralarında video varsa canlı oynasın.

https://github.com/samasarvii/2026-wrapped reposunu indir, içindeki 2026-wrapped/SKILL.md dosyasını oku ve adımlarını uygula. Gereken her şeyi kendin kur. Repoyu indiremezsen bana söyle, zip dosyasını ben ekleyeyim; videoyu başka yöntemle yapma.

Versiyon: fotoğraflarımın tamamı görünsün. Kenarlarına bulanık bant, boşluk ya da çerçeve ekleme. Fotoğrafları yılın sırasıyla attım: 12 taneyse ocaktan aralığa ay adlarını yaz, 12 değilse ay yazmadan yap. Bana soru sorma, onay bekleme. Yerleşime sen karar ver, kareleri kendin kontrol et ve videoyu indirebileceğim sessiz bir MP4 olarak ver. Beğenmediğim yer olursa ben söylerim.

Yalnızca benim fotoğraflarımı kullan, yüzümü değiştirme, yeni görsel üretme. Benimle Türkçe ve sade konuş.
```

Claude soru sormadan videoyu verir. Ay adları çıksın istiyorsan ocaktan aralığa sırayla 12 fotoğraf ekle. Tam ekran istersen "Versiyon" satırına "tam ekran 9:16" yaz.

Claude repoyu indiremediğini söylerse [2026-wrapped.zip dosyasını indirip](https://github.com/samasarvii/2026-wrapped/raw/main/2026-wrapped.zip) sohbete ekle.

## Claude Code kullanıyorsan

Şunu yapıştır:

```
https://github.com/samasarvii/2026-wrapped reposundaki 2026-wrapped klasörünü ~/.claude/skills/ içine kopyala ve SKILL.md'deki kurulumu yap.
```

Sonra Claude Code'u yeniden aç ve `/2026-wrapped` yazıp fotoğraflarının olduğu klasörü söyle.

## Hangi fotoğraflar güzel durur?

- Yüzünün net olduğu bir açılış fotoğrafı
- Yanında boş yer olanlar: duvar, kapı, gökyüzü, zemin. Önceki fotoğraf oraya yerleşiyor
- Yalnızca yüzünün göründüğü yakın çekimlerden en çok bir iki tane
- Hepsi dikey ya da hepsi yatay olsun. Karışık atarsan farklı olan biraz kesilir

## Beğenmediğin yeri söyle

> 3. fotoğraftaki küçük kare sola gelsin.

> Daha hızlı geçsin.

> Başlıkta benim adım yazsın.

> Gece fotoğrafları çok, flaş görünümü yap.

> Tam ekran dikey olanını da ver.

> Ay adlarını Türkçe yaz.

## Müzik

Video sessiz geliyor. Şarkıyı paylaşırken Instagram'da ekle. Hazır ritim Vintage Vuitton (earfzilla) için ayarlı. Başka bir şarkı seçersen temposunu (BPM) Claude'a söyle, geçişler ona göre ayarlanır.

Yazı fontları Inter, Courier Prime, Bodoni Moda ve Archivo, hepsi açık lisanslı (SIL OFL, metinleri `font` klasöründe).

---

Daha fazlası Instagram'da: [@tech.ai.stuff](https://www.instagram.com/tech.ai.stuff/)
