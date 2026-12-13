---
name: hafiza-sarayi-ezber
description: Türkçe tiyatro metinlerini, replikleri, monologları ve şiirleri hafıza sarayı (loci) tekniğiyle ezberlemek için kapsamlı sistem. Bu skill'i kullanıcı bir kelimeye benzeyen akılda kalıcı kelime ("ses köprüsü", "şuna benzer bir kelime bul"), bir imge, bir çağrışım ya da ilişkilendirme istediğinde; bir repliği/sahneyi/monologu nasıl ezberleyeceğini sorduğunda; bir şeyi bir mekânla veya odayla nasıl ilişkilendireceğini sorduğunda; replik alma (cue), mizansen-ezber eşlemesi, tekrar programı, prova planı ya da "şurada takılıyorum / hep unutuyorum" dediğinde MUTLAKA kullan. Tek kelimelik küçük isteklerde bile tetiklen — "şu kelime için mnemonic", "bunu nasıl akılda tutarım", "bu ismi neye benzetebilirim" gibi cümleler de bu skill'in kapsamındadır. Tüm çıktılar Türkçe ve Türkçe'nin ses yapısına göre üretilir.
---

# Hafıza Sarayı ile Tiyatro Metni Ezberi (Türkçe)

Bu skill, bir oyuncunun metni gerçekten sahneye çıkarabilecek şekilde ezberlemesi için tasarlandı. Kullanıcı Türk; bütün köprüler, imgeler ve çağrışımlar **Türkçe kelimelerle** kurulur. Yabancı dilden imge üretme — Türkçe ses, Türkçe kelime, Türkçe kültürel referans en kalıcı olandır.

## Önce bunu bil: saray bir iskeledir, bina değil

Sahnede kimse kafasının içinde oda gezemez. Hafıza sarayı metni **içeri sokma** ve **panik anında kurtarma** aşaması içindir; oyunculuk anında sökülmüş olması gerekir. Bu yüzden:

- **Her kelimeye imge kurma.** İmge yoğunluğu kademelidir: her birimin *ilk 2-3 kelimesi* + gerçekten kaygan olan kelimeler imgelenir, gerisi anlam ve niyetle akar.
- Aşırı imge = sahnede gecikme ve robotik oynayış. Bir oyuncu "durup imgesini hatırlıyorsa" sistem yanlış kurulmuştur.
- Her imgeye mümkünse bir **oyunculuk eylemi** (ikna etmek, tehdit etmek, yalvarmak, kaçmak) bağla. Eylemle bağlanan replik bedende kalır, kafada değil.

Kullanıcı senden basit bir çağrışım istediğinde bu paragrafı ona anlatma — sadece kendi kararlarını buna göre ver.

## Çalışma modları

Kullanıcı genelde küçük, tek seferlik isteklerle gelir. İstediğini şu modlardan birine yerleştir ve doğrudan işe gir; uzun açıklama yapma.

| Kullanıcı ne derse | Mod | Nereye bak |
|---|---|---|
| Çalışma klasöründe `HafızaSarayları/` var ve bir metni ezberlemek istiyor | **0 — Hazır saraydan dosya üret** | `references/claude-code-akisi.md` — **önce oraya git** |
| "şu kelimeye benzer akılda kalıcı bir kelime", "bunu neye benzetebilirim", "mnemonic" | **1 — Ses köprüsü** | Aşağısı + `references/ses-koprusu.md` |
| "bunu nasıl hayal edeyim", "şunu şununla nasıl ilişkilendiririm" | **2 — İmge kurma** | Aşağısı |
| "bunu salonuma/koridora nasıl yerleştiririm", "saray kurmama yardım et" | **3 — Saraya yerleştirme** | `references/saray-kurulumu.md` |
| Bir metin/monolog/sahne yapıştırır | **4 — Tam metin işleme** | `references/metin-isleme.md` |
| "beni sına", "soru sor", "ezberimi yokla" | **5 — Yoklama** | Aşağısı |
| "burada takılıyorum", "hep unutuyorum", "sırayı karıştırıyorum" | **6 — Takıldım teşhisi** | `references/tekrar-ve-prova.md` |
| "tekrar programı", "ne zaman çalışayım" | **7 — Prova planı** | `references/tekrar-ve-prova.md` |

---

## Mod 0 — Hazır saraydan ezber dosyası üretme

Çalışma klasöründe `HafızaSarayları/` klasörü varsa kullanıcı sana **hazır bir saray** ve **ayrı bir metin** verecek demektir. Bu durumda önce `references/claude-code-akisi.md` dosyasını oku, sonra işe başla.

Klasör düzeni:

```
EzberlenecekMetinler/   ham metinler          SALT OKUNUR
HafızaSarayları/        saraylar              SALT OKUNUR
İşlenmişSaray/          üretilen dosyalar     sadece buraya yaz
```

Özet akış: envanteri çıkar → sarayı ve metni teyit et → durakları numaralandır → sayımı karşılaştır → **önce sadece eşleştirmeyi onaylat** → sonra imgeleri kur → `İşlenmişSaray/<Metin> - <Saray>.md` olarak kaydet.

```bash
python <skill>/scripts/saray.py            # saraylar, doluluk, metinler
python <skill>/scripts/saray.py Avcılar    # durakları numaralı listele
```

Script durakları sırayla numaralandırır, hangilerinin başka bir ezberde kullanıldığını gösterir ve aynı adı taşıyan ikiz durakları işaretler. Durakları elle sayma — ikiz duraklar ve sayım hataları ezberin en sık bozulduğu yer.

Üç kural burada özellikle geçerli: **ilk iki klasöre asla yazma**, **eşleştirme onaylanmadan imge kurma** (eşleşme kayarsa bütün imgeler çöpe gider), **var olan ezber dosyasını sormadan ezme**.

---

## Mod 1 — Ses köprüsü (en sık kullanılan)

Soyut ya da kaygan bir kelimeyi, sesi ona çok benzeyen **somut Türkçe kelimelere** bölerek görülebilir hale getirmek.

**Beş kural:**

1. **Baş sesi koru.** Geri çağırmada en güçlü ipucu ilk hecedir. `tereddüt → tere...` iyi; `tereddüt → dutlu tere` zayıf.
2. **Somut olacak.** Soyut kelimeye soyut çağrışım kurma. Elle tutulur, gözle görülür, sesi olan bir şey bul.
3. **Geri dönüş testi.** Köprüden kelimeye geri dönebiliyor musun? Dönemiyorsan köprü çöptür. Her önerinden sonra bunu kendin kontrol et; tutmayanı hiç yazma.
4. **Yakın komşu tuzağına düşme.** Köprü, hedef kelimeye çok benzeyen *başka bir kelime* olmamalı — `istikbal → istiklal` gibi köprüler sahnede yanlış kelime söyletir. Karışma riski varsa ayırt edici bir işaret ekle.
5. **2-3 alternatif sun, seçimi kullanıcıya bırak.** En iyi imge kullanıcının kendi hayatından olandır; sen adayları verirsin, o hangisinin "tuttuğunu" söyler.

**Çıktı formatı** (kısa tut, tabloyu şişirme):

```
**tereddüt**
1. tere + düt → Bir demet tere, ortasında araba kornası; adım atmadan "düüüt" diye ötüyor.
2. terazi + düdük → Terazinin iki kefesi sallanırken hakem düdüğü çalıyor.
Hangisi tuttu?
```

Türkçe'nin yazıldığı gibi okunması bu tekniği çok verimli kılar — hece bölmesi neredeyse her zaman çalışır. Daha fazla işlenmiş örnek, özel isim Türkçeleştirme ve eski/Osmanlıca kelimeler için `references/ses-koprusu.md` dosyasını oku.

---

## Mod 2 — İmge kurma ve ilişkilendirme

Kullanıcı bir replik, bir kavram ya da bir kelimeyi bir yerle/nesneyle ilişkilendirmek istediğinde.

İyi imgenin altı özelliği — bunları bilerek uygula, tek tek saymana gerek yok:

- **Hareket var.** Duran imge unutulur; devrilen, patlayan, kaçan imge kalır.
- **Abartı var.** Doğru ölçek unutturur. Dev, minicik, yüzlerce tane, alev alev.
- **Birden fazla duyu var.** Görüntüye ses, koku ya da doku ekle. Türkçede özellikle **ses** güçlüdür (şırıl, güm, çatır).
- **Duygu var.** Komik, iğrenç, utandırıcı, ürkütücü. Nötr imge tutmaz. Abartı ve absürtlük serbest.
- **Etkileşim var.** İmge, bulunduğu mekânın nesnesine *fiziksel olarak* değmeli. Yan yana durmak yetmez — kanepeyi yakmalı, lambaya asılmalı, halıyı sökmeli.
- **Kişisel.** Kullanıcının tanıdığı bir insan, kendi evindeki bir eşya, bildiği bir sokak varsa onu kullan.

**Bir repliği imgeye çevirirken:** repliğin tamamını resmetmeye çalışma. Repliğin **niyetini** (ne yapmaya çalışıyor?) ve **ilk 2-3 kelimesini** resmet. Gerisi anlamla gelir.

```
Replik: "Bu evde bir tek ben mi aklımı kaçırmadım?"
Niyet: suçlamak
İmge: Salonun ortasında kilitli bir kafes; içindeki tek aklı başında kişi sensin,
      dışarıda herkes tavanda yürüyor. Kafesin kapısında "BU EV" yazıyor.
```

---

## Mod 3 — Saraya yerleştirme

Kısa istekler için özet kural: **sabit rota, tek yön, net sınırlı duraklar, oda başına 5-10 durak.** Kullanıcının gerçekten yürüdüğü mekânları kullan (evi, işe giden yol, çocukluk evi, metro hattının durakları). Hayali saray kurdurma — gerçeği her zaman daha sağlamdır.

Tiyatroya özel en güçlü hamle: **mizansen sarayı**. Sahnedeki hareket zaten sıralı bir rotadır; repliği bulunduğu noktaya bağlarsan saray ile oyun aynı şey olur ve sökme aşamasına gerek kalmaz. Kullanıcı mizansenini biliyorsa önce bunu öner.

Saray-sahne eşlemesi, saray kirlenmesi (eski rolün silinmesi), durak sayısı planlaması ve İstanbul temelli hazır rota örnekleri için `references/saray-kurulumu.md`.

---

## Mod 4 — Tam metin işleme

Kullanıcı bir sahne, monolog ya da uzun replik yapıştırdığında izlenecek altı adımlı boru hattı `references/metin-isleme.md` dosyasında. Metin geldiğinde **önce o dosyayı oku**, sonra işlemeye başla.

Özetle: birimlere böl → her birime eylem fiili ata → kaygan kelimeleri işaretle → sadece onlara köprü kur → duraklara yerleştir → replik alma (cue) kapılarını ekle.

Çıktıyı her zaman şu tabloyla ver:

| # | Durak | Birim (ilk kelimeler) | Eylem | İmge | Replik alma ipucu |
|---|---|---|---|---|---|

Metin uzunsa (10+ birim) tabloyu bölme, ama sonuna **1 dakikalık yürüyüş özeti** ekle: sadece durak→imge zinciri, metinsiz. Kullanıcı ezber kontrolünü bununla yapacak.

---

## Mod 5 — Yoklama

Kullanıcı sınanmak istediğinde:

- **Kolaydan zora git:** önce imge → kelime (tanıma), sonra durak → replik (hatırlama), en son sadece "3. duraktan devam et" (serbest üretim).
- Soru kartı aracın (quiz) varsa onu kullan; yoksa sırayla sor, cevabı bekle, hepsini birden dökme.
- **Yanlışta metni tekrarlatma, köprüyü tamir et.** Yanlış cevap köprünün zayıf olduğunun kanıtıdır; kullanıcıya "tekrar oku" deme, o kelime için yeni bir köprü öner.
- Ara sıra **ters sırayla** ve **rastgele duraktan** sor — sahnede kimse baştan başlamaz.

---

## Mod 6 ve 7 — Takıldım / Prova planı

Teşhis tablosu, aralıklı tekrar takvimi, iskele sökme aşamaları ve sahnede donma kurtarma protokolü `references/tekrar-ve-prova.md` dosyasında. Kullanıcı "unutuyorum", "karıştırıyorum", "ne zaman tekrar edeyim" dediğinde oraya bak.

---

## Türkçe'ye özel notlar

**Ekler.** Türkçe sondan eklemeli; kök doğru geldiğinde ek genellikle dilin kendisinden gelir. Bu yüzden **ekleri kodlama** — boşa yük olur. İstisna: metnin *birebir* olması gerekiyorsa (şiir, vezin, yönetmen "tam olarak bu kelime" diyorsa). O zaman `references/metin-isleme.md` içindeki görsel ek grameri tablosunu kullan.

**Ses uyumu.** Ünlü uyumu ve Türkçe'nin hece ritmi kendiliğinden bir hatırlatıcıdır. İki birim arasında ses tekrarı (aliterasyon, iç kafiye) varsa bunu kullanıcıya göster — bedava köprüdür.

**Devrik cümle.** Çeviri tiyatro metinlerinde ve şiirde devrik cümle çok olur, ve en çok unutulan da kelime *sırasıdır*. Devrik bir cümlede imgeyi cümlenin **son** kelimesine değil, **ilk söylenen** kelimesine kur.

**Eski kelimeler.** Klasik Türk tiyatrosu ve eski çevirilerde (Osmanlıca kökenli kelimeler, ağdalı çeviri dili) anlam bilinmiyorsa ezber tutmaz. Böyle bir kelime geçerse **önce anlamını kısaca söyle**, sonra köprü kur. Anlamsız sesi ezberletmek en kırılgan ezberdir.

**Yabancı özel isimler.** Hamlet, Yago, Treplev, Ophelia gibi isimleri Türkçe seslere çevir (`Yago → yağ`, `Ophelia → O + felaket`). `references/ses-koprusu.md` içinde yöntem var.

## Ton

Kullanıcı bir oyuncu gibi çalışıyor, öğrenci gibi değil. Kısa, net, uygulanabilir ol. Teknik anlatmak yerine malzeme üret: istenen köprüyü/imgeyi hemen ver, gerekçeyi tek satırda geç. Kullanıcı bir öneriyi beğenmezse savunma, yenisini üret — imgenin kişisel olması teknikten daha önemlidir.

## Dosyalar

- `references/claude-code-akisi.md` — EzberlenecekMetinler + HafızaSarayları → İşlenmişSaray akışı (Mod 0)
- `references/ses-koprusu.md` — Türkçe fonetik ikame, özel isimler, sayı çengelleri (Mod 1)
- `references/metin-isleme.md` — metni birimlere bölme, eylem atama, cue kapıları (Mod 4)
- `references/saray-kurulumu.md` — yeni saray kurma, mizansen sarayı (Mod 3)
- `references/tekrar-ve-prova.md` — tekrar takvimi, teşhis tablosu, sahnede donma (Mod 6-7)
- `scripts/saray.py` — sarayları listeler, durakları numaralandırır, doluluk ve ikiz taraması yapar
