# Claude Code İş Akışı — Hazır Saraydan Ezber Dosyası Üretme

Çalışma klasöründe `HafızaSarayları/` varsa bu akışı izle. Kullanıcı ham metni doğrudan sohbete yapıştırdıysa bu dosya geçerli değil, `metin-isleme.md`'ye git.

## İçindekiler

1. Klasör düzeni
2. Akış — yedi adım
3. Script
4. Eşleştirme onayı — atlanamaz adım
5. Dosya adı ve frontmatter
6. Çıktı şablonu
7. Doluluk nasıl hesaplanır
8. Değişmez kurallar

---

## 1. Klasör düzeni

```
<çalışma klasörü>/          ör. ~/Memory
├── EzberlenecekMetinler/   ham metinler — SALT OKUNUR
│   └── Shylock Tiradı.md
├── HafızaSarayları/        saraylar — SALT OKUNUR
│   ├── Avcılar.md
│   └── Yazlık_Mind_Palace.md
└── İşlenmişSaray/          senin ürettiğin dosyalar — sadece buraya yaz
    └── Shylock Tiradı - Avcılar.md
```

İlk iki klasör kullanıcıya ait; oralara hiçbir şey yazma. Üretilen her şey `İşlenmişSaray/` altına gider. Klasör adları farklıysa script'e `--kok` ver ya da yolları elle kullan, ama yazma/okuma ayrımı aynı kalır.

## 2. Akış — yedi adım

**1. Envanteri çıkar.** Script'i argümansız çalıştır: mevcut saraylar, durak sayıları, doluluk ve `EzberlenecekMetinler/` içindeki metinler tek ekranda gelir. Adım 1'de bunu yap, tek tek `ls` çekme.

**2. Sarayı seç.** Kullanıcıya hangi sarayı kullanacağını sor. Tek saray olsa bile teyit al — yeni bir saray ekliyor olabilir. Metni de kullanıcı söylemediyse sor; `EzberlenecekMetinler/` içinde tek dosya varsa "şunu işliyorum, doğru mu?" diye onayla.

**3. Durakları çıkar.** Script'i saray adıyla çalıştır. Gözle sayma — ikiz duraklar ve toplam sayı script'ten gelir.

**4. Sayımı karşılaştır.** Metni birimlere böl (`metin-isleme.md` Adım 1) ve birim sayısını boş durak sayısıyla kıyasla:
- Birim > boş durak → söyle; ya saray genişletilecek ya birimler birleştirilecek.
- Birim ≪ durak → hangi duraktan başlanacağını sor. Varsayılan: ilk boş durak.
- Bölüm sınırları oda sınırlarına denk düşüyorsa bunu belirt; sarayın en değerli özelliği budur.

**5. Eşleştirmeyi onaylat.** Bölüm 4 — asla atlama.

**6. İşle.** Onay geldikten sonra `metin-isleme.md` Adım 2–6: eylem fiilleri, kaygan kelimeler, köprüler, imgeler, cue kapıları, ikiz ayırt edicileri.

**7. Kaydet ve özetle.** Dosyayı `İşlenmişSaray/` altına yaz, sonra sohbette **kısa** özet ver: kaç durak kullanıldı, hangi aralık, hangi eşleşmeler anlamca örtüştüğü için imgesiz bırakıldı, ilk provada neye bakılacak. Tabloyu sohbete tekrar dökme — dosyada var.

## 3. Script

`scripts/saray.py` skill klasörünün içindedir; tam yoluyla çağır (kurulum yerine göre, ör. `~/.claude/skills/hafiza-sarayi-ezber/scripts/saray.py`). Çalışma klasöründen çalıştır, `--kok` vermene gerek yok.

| Komut | Ne verir |
|---|---|
| `python .../saray.py` | Saraylar + durak/dolu/boş sayıları + metin listesi |
| `python .../saray.py Avcılar` | Durakları sırayla, tam yollu, dolu ve ikiz işaretli |
| `python .../saray.py Avcılar --bos` | Sadece boş duraklar |
| `python .../saray.py Avcılar --ozet` | Tek satır sayım |
| `--kok ~/Memory` | Çalışma klasörü dışından çalıştırırken |

Saray adını Türkçe karakterle de ASCII ile de yazabilirsin (`Avcılar`, `avcilar`, `Yazlik` hepsi çalışır). macOS'un dosya adlarını NFD saklaması da hesaba katılmıştır.

Ayrıştırma kuralı: **çocuğu olmayan her düğüm bir duraktır.** `### Oda` + `- Durak` biçimini de düz girintili madde listesini de okur. Saf Python 3, kurulum gerekmez. Script çalışmazsa elle ayrıştır, aynı kuralı uygula ve ikizleri kendin tara.

## 4. Eşleştirme onayı — atlanamaz adım

İmge kurmadan önce **sadece durak–cümle eşleşmesini** göster. İmgesiz, kısa:

```
 1. Ahsen'in odası > Yatak ......... Balık yemi olarak kullanılır
 2. Ahsen'in odası > Beyaz Dolap ... Hiç kimseyi doyurmasa bile...
19. Yatak odası > Dolap ........... kışın soğuğunu, yazın sıcağını ⭐
```

- ⭐ ile durağın cümleyle **zaten anlamca örtüştüğü** yerleri işaretle (dolap/mevsim, klozet/zehir, komodin/silah). Bunlara imge kurma — en dayanıklı ezber tipi zaten bu, imge eklemek zayıflatır.
- Kaydırma öneriyorsan gerekçesiyle söyle: "22'yi 23'e al, çamaşır makinesinin dönüşü öç almaya daha yakın."
- Onay gelmeden imge kurma. İmge kurmak pahalı; eşleşme bir durak kayarsa yapılan iş çöpe gider.

Kullanıcı eşleştirmeyi kendisi yapıp kilitlediyse bu adım denetime dönüşür: rota tek yön mü, ikizler ayrışmış mı, sayım tutuyor mu — söyle ve devam et.

## 5. Dosya adı ve frontmatter

**Ad:** `İşlenmişSaray/<Metin adı> - <Saray adı>.md`

Örnek: `İşlenmişSaray/Shylock Tiradı - Avcılar.md`

Metin adını ham dosyanın adından al (`EzberlenecekMetinler/Shylock Tiradı.md` → `Shylock Tiradı`). Böylece üç klasör birbirine bakarak okunabilir kalır. Kullanıcı başka bir sıra isterse ona uy ve sonraki dosyalarda aynı sırayı koru.

**Frontmatter** — doluluk hesabı buna bakıyor, eksiksiz yaz:

```yaml
---
saray: Avcılar
metin: Shylock Tiradı
kaynak: EzberlenecekMetinler/Shylock Tiradı.md
duraklar: 1-30
durak-sayisi: 30
bolumler: 5
tarih: 2026-09-18
durum: çalışılıyor
---
```

- `saray`: saray dosyasının adıyla birebir aynı (uzantısız), yoksa doluluk eşleşmez.
- `duraklar`: `1-30`, dağınıksa `1-12, 40-55`.
- `durum`: `çalışılıyor` / `oturdu` / `arşiv`. **`arşiv` olanların durakları boş sayılır** — rol bittiğinde dosyayı silmek yerine bunu yap.

## 6. Çıktı şablonu

Frontmatter'dan sonra bu sıra sabit kalsın:

1. `# <Metin adı> — <Saray adı>` ve saray dosyasına link (`[[Avcılar]]`)
2. **Değişiklikler** — eşleştirmede yapılan kaydırmalar, çıkarılan/eklenen duraklar, ham metinde görülen yazım hataları
3. **Bölüm tabloları** — başlıkta eylem fiili, altında `# | Durak | Satır | İmge`
4. **Ayırt edici işaretler** — ikiz durak ve ikiz replik tablosu
5. **Ton yayı** — rotanın fiziksel gidişi metnin yayıyla nasıl örtüşüyor
6. **Yürüyüş özeti** — kod bloğu içinde, metinsiz, oda başlıklarıyla ayrılmış
7. **Tekrar programı** ve **takılırsan** tabloları

## 7. Doluluk nasıl hesaplanır

`İşlenmişSaray/*.md` dosyalarının frontmatter'ları taranır; `saray` alanı eşleşen ve `durum: arşiv` olmayanların `duraklar` aralıkları birleştirilir. Ayrı bir kayıt dosyası **yok** — senkron sorunu çıkmasın diye her ezber dosyası kendi doluluğunu taşır.

## 8. Değişmez kurallar

- **`HafızaSarayları/` ve `EzberlenecekMetinler/` salt okunur.** Doluluk notu, imge, işaretleme, yazım düzeltmesi — hiçbiri oraya yazılmaz. Saray dosyaları kullanıcının mind map'i, temiz kalmalı.
- **Ham metni değiştirme.** Yazım hatası görürsen çıktının "Değişiklikler" bölümünde belirt.
- **Var olan bir ezber dosyasını ezme.** Aynı ad varsa sor: üstüne mi yazılsın, `-v2` mi açılsın.
- **Aynı durağı iki ezbere verme.** Script dolu diyorsa başka aralık öner; kullanıcı ısrar ederse saray kirlenmesi riskini bir cümleyle söyle ve devam et.
