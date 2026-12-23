# 2026 Wrapped

<a href="https://github.com/samasarvii/2026-wrapped/raw/main/assets/ornek-4x3.mp4"><img src="assets/ornek.gif" width="62%" alt="4:3 örnek: örgü sahneler sırayla birbirinin içinden çıkıyor, solda my 2026, sağda wrapped yazıyor."></a>

**Yılından 6-12 fotoğraf seç, Claude onları birbirinin içinden çıkan bir videoya çevirsin.**

## Promptu kopyala

Bu, iç içe açılan versiyonun promptu. Altı kutulu olan [aşağıda](#yeni-6-kutulu-versiyon).

**Tek dokunuşla kopyalamak için: [samasarvii.github.io/2026-wrapped](https://samasarvii.github.io/2026-wrapped/)**

Claude'da yeni bir sohbet aç, fotoğraflarını yılın sırasıyla ekle, bunu yapıştır. Kutunun sağ üstündeki düğme hepsini kopyalar.

```
Ekteki fotoğraflarımdan 2026 Wrapped videomu yap. Her fotoğraf bir sonraki fotoğrafın içinden çıksın. Aralarında video varsa canlı oynasın.

https://github.com/samasarvii/2026-wrapped reposunu indir, içindeki 2026-wrapped/SKILL.md dosyasını oku ve adımlarını uygula. Gereken her şeyi kendin kur. Repoyu indiremezsen bana söyle, zip dosyasını ben ekleyeyim; videoyu başka yöntemle yapma.

Versiyon: yatay 4:3. Önceki fotoğraf, yeni fotoğraftaki gerçek bir yere otursun: duvara, tabloya, kapıya, pencereye, ekrana. Orada gerçekten duruyormuş gibi görünsün, önünde kolum ya da bir lamba varsa arkasında kalsın. Havada duran düz kare koyma, kenarlara bulanık bant ekleme.

Fotoğrafları yılın sırasıyla attım: 12 taneyse ocaktan aralığa ay adlarını yaz, 12 değilse ay yazmadan yap. Bana soru sorma, onay bekleme. Yerleşime sen karar ver, kareleri kendin kontrol et ve videoyu indirebileceğim sessiz bir MP4 olarak ver. Beğenmediğim yer olursa ben söylerim.

Yalnızca benim fotoğraflarımı kullan, yüzümü değiştirme, yeni görsel üretme. Benimle Türkçe ve sade konuş.
```

Takılırsan adımlar [aşağıda](#kod-bilmeden-claude-uygulaması).

## Yeni: 6 kutulu versiyon

<a href="https://github.com/samasarvii/2026-wrapped/raw/main/assets/ornek-kutular.mp4"><img src="assets/ornek-kutular.gif" width="36%" alt="Örgü sahneler hızla akıyor, küçülüyor ve ocak-şubattan kasım-aralığa altı kutuya yerleşiyor."></a>

Fotoğrafların hızla akıyor, küçülüyor ve ikişer aylık altı kutuya yerleşiyor. Her kutuda bir fotoğrafın kalıyor. Dikey 9:16, yaklaşık 10 saniye, sessiz.

**Tek dokunuşla kopyalamak için: [samasarvii.github.io/2026-wrapped/kutular](https://samasarvii.github.io/2026-wrapped/kutular/)**

Claude'da yeni bir sohbet aç, yılın sırasıyla **18 fotoğraf** ekle (her iki ay için 3 tane, daha azı da olur), bunu yapıştır:

```
Ekteki fotoğraflarımdan 6 kutulu yıl özeti videomu yap. Fotoğraflar hızla aksın, küçülsün ve ocak-şubattan kasım-aralığa altı kutuya yerleşsin.

https://github.com/samasarvii/2026-wrapped reposunu indir, içindeki 2026-kutular/SKILL.md dosyasını oku ve adımlarını uygula. Gereken her şeyi kendin kur. Repoyu indiremezsen bana söyle, zip dosyasını ben ekleyeyim; videoyu başka yöntemle yapma.

Fotoğrafları yılın sırasıyla attım. Çekim tarihi görünenleri kendi ayına koy, görünmeyenleri attığım sıraya göre böl. Her kutuda en güzel, en net fotoğrafım kalsın. Yüzüm kesilmesin.

Bana soru sorma, onay bekleme. Kareleri kendin kontrol et ve videoyu indirebileceğim dikey, sessiz bir MP4 olarak ver. Beğenmediğim yer olursa ben söylerim.

Yalnızca benim fotoğraflarımı kullan, yüzümü değiştirme, yeni görsel üretme. Benimle Türkçe ve sade konuş.
```

Claude repoyu indiremezse [2026-kutular.zip dosyasını](https://github.com/samasarvii/2026-wrapped/raw/main/2026-kutular.zip) sohbete ekle. Claude Code kullanıyorsan `2026-kutular` klasörünü `~/.claude/skills/` içine kopyala, sonra `/2026-kutular` yaz.

## Örnek videolar

**Yatay 4:3.** [Videoyu indir](https://github.com/samasarvii/2026-wrapped/raw/main/assets/ornek-4x3.mp4)

**İstersen böyle, tam ekran 9:16:** [Videoyu indir](https://github.com/samasarvii/2026-wrapped/raw/main/assets/ornek-9x16.mp4)

<a href="https://github.com/samasarvii/2026-wrapped/raw/main/assets/ornek-9x16.mp4"><img src="assets/ornek-dikey.gif" width="36%" alt="9:16 örnek: kupa fotoğrafı daktilodaki kâğıtta, o laptop ekranında, o da telefon ekranında duruyor."></a>

## Nasıl görünüyor?

Her fotoğraf bir sonrakinin içinde bir yere oturuyor: tabloya, pencereye, ekrana, duvara. Kamera şarkının ritmiyle geriye açılıyor, yılın tek videoda akıyor. Fotoğrafların kendi fotoğrafların, yapay zekâ görsel üretmiyor.

## Üç versiyon var

1. **Yatay 4:3:** 6-12 fotoğraf, ay adı yok.
2. **Tam ekran 9:16:** 6-12 fotoğraf, ay adı yok. Fotoğrafların çoğu dikeyse bunu seç.
3. **12 ay:** her fotoğrafta ayının adı yazar, january'den december'a. Bunun için **12 fotoğraf** gerekir. Ocaktan aralığa sırayla ekle, Claude ayları bu sıraya göre yazar.

Fotoğrafların arasına **1-2 kısa video** da koyabilirsin: konser, deniz, doğum günü. Sırası gelince canlı oynar, küçülünce de oynamaya devam eder.

## Kod bilmeden: Claude uygulaması

1. Claude'da kod çalıştırma özelliği açık olsun (Ayarlar içinde, yetenekler bölümünde).
2. Yeni bir sohbet aç, 6-12 fotoğrafını **dosya olarak** ekle.
3. Yukarıdaki [promptu](#promptu-kopyala) yapıştır ve gönder.

Claude soru sormadan videoyu verir. Ay adları çıksın istiyorsan ocaktan aralığa sırayla 12 fotoğraf ekle. Başka boyut istersen "yatay 4:3" yerine "tam ekran 9:16" ya da "fotoğrafın tamamı görünsün" yaz.

Claude repoyu indiremediğini söylerse [2026-wrapped.zip dosyasını indirip](https://github.com/samasarvii/2026-wrapped/raw/main/2026-wrapped.zip) sohbete ekle.

## Claude Code kullanıyorsan

Şunu yapıştır:

```
https://github.com/samasarvii/2026-wrapped reposundaki 2026-wrapped klasörünü ~/.claude/skills/ içine kopyala ve SKILL.md'deki kurulumu yap.
```

Sonra Claude Code'u yeniden aç ve `/2026-wrapped` yazıp fotoğraflarının olduğu klasörü söyle.

## Hangi fotoğraflar güzel durur?

- Yüzünün net olduğu bir açılış fotoğrafı
- Arkanda ekran, ayna, tablo, pencere, kapı ya da düz bir duvar görünenler. Önceki fotoğraf oraya yerleşiyor
- Yalnızca yüzünün göründüğü yakın çekimlerden en çok bir iki tane
- Çoğu yataysa 4:3, çoğu dikeyse 9:16 seç

## Beğenmediğin yeri söyle

> 3. fotoğraf ekrandan taşıyor.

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
