# Metin İşleme — Sahneden Saraya Altı Adım

Kullanıcı bir replik, monolog, sahne ya da şiir yapıştırdığında bu dosyadaki sırayı izle.

## İçindekiler

1. Adım 1 — Birimlere bölme
2. Adım 2 — Eylem fiili atama
3. Adım 3 — Kaygan kelimeleri işaretleme
4. Adım 4 — Köprü ve imge kurma
5. Adım 5 — Duraklara yerleştirme
6. Adım 6 — Replik alma (cue) kapıları
7. Çıktı formatı
8. Özel durumlar: listeler, tekrarlar, şiir, sayılar, uzun monolog
9. Görsel ek grameri (sadece birebir ezber gerekiyorsa)

---

## Adım 1 — Birimlere bölme

Metni cümlelere değil, **birimlere** (beat) böl. Bir birim = tek bir niyetin sürdüğü parça. Genelde 1-3 cümle, bazen tek kelime.

Birim sınırı şuralarda olur:
- Niyet değiştiğinde (yalvarmaktan tehdide geçiş)
- Konu değiştiğinde
- Partner araya girdiğinde
- Fiziksel bir hareket olduğunda (ayağa kalkma, dönme)

Kural: **bir birime bir durak.** 40 satırlık monolog 40 durak değil, 8-12 durak demektir.

## Adım 2 — Eylem fiili atama

Her birime "burada ne *yapıyorum*?" sorusunun cevabını yaz. Sıfat değil, **geçişli fiil**: suçlamak, kandırmak, yatıştırmak, sıkıştırmak, oyalamak, teslim olmak.

Bu adım atlanamaz. Eylem fiili olmayan ezber kelime ezberidir ve sahnede ölür; eylemle bağlanan replik bedende taşınır ve kelimeyi unutsan bile doğaçlama devam edebilirsin.

## Adım 3 — Kaygan kelimeleri işaretleme

Metnin tamamına imge kurma. Sadece şunlar işaretlenir:

- Birimin **ilk 2-3 kelimesi** (giriş noktası — en kritik)
- Soyut kelimeler (tereddüt, ihtiras, mukadderat)
- Özel isimler, yer adları, sayılar, tarihler
- Eş anlamlıyla karıştırılabilecek kelimeler (yönetmen "tam olarak bu kelime" diyorsa)
- Devrik cümlelerde sıranın kritik olduğu noktalar
- Kullanıcının daha önce takıldığını söylediği yerler

Gerisi anlamla ve eylemle akar. Bu ayrımı yapmak bu skill'in en önemli işidir — her kelimeye imge kurmak ezberi hızlandırmaz, yavaşlatır.

## Adım 4 — Köprü ve imge kurma

İşaretlenen kelimeler için `ses-koprusu.md` yöntemini uygula. Birimin geri kalanı için tek bir **çatı imge** kur: eylem fiilini gösteren, birimin ilk kelimelerini içeren, hareketli ve abartılı tek bir sahne.

```
Birim: "Sen bana bunu söyleyemezsin. Bu evde kimin ne yaptığını en iyi ben bilirim."
Eylem: hükmetmek
İlk kelimeler: "Sen bana"
Çatı imge: Dev bir işaret parmağı ("sen") tabağın ("bana") içine batıyor, tabak çatlıyor;
           çatlaktan evin maketi çıkıyor ve tüm odaları aydınlanıyor.
```

## Adım 5 — Duraklara yerleştirme

Çatı imgeyi durağın nesnesiyle **fiziksel temas** kurdurarak yerleştir. Yan yana koyma — değdir, yak, kır, as, sar.

Sıra kontrolü: yerleştirme bittikten sonra rotayı zihinde baştan sona yürü ve her durakta bir şey olup olmadığını doğrula. Boş durak kalmışsa ya birim atlanmıştır ya imge zayıftır.

## Adım 6 — Replik alma (cue) kapıları

Diyalogda asıl zorluk kendi replikleri değil, **ne zaman gireceğini** bilmektir. Bunun için her durağın *girişine* bir kapı imgesi koy:

- Partnerin repliğinin **son 2-3 kelimesini** al.
- Bunu duraktaki kapının/eşiğin üstüne yerleştir — bir tokmak, bir tabela, bir zil.
- Böylece partner o kelimeleri söylediğinde kapı açılır ve o durağın imgesi devreye girer.

```
Partner: "...zaten hiç anlamadın beni."
Kapı imgesi: Kapının tokmağı yerinde dev bir kulak, "anlamadın" duyunca kapı kendiliğinden açılıyor.
```

Tek kişilik monologda bu adım atlanır; onun yerine duraklar arası geçişe fiziksel bir hareket bağla.

## Çıktı formatı

Her zaman bu tablo:

| # | Durak | Birim (ilk kelimeler) | Eylem | İmge | Replik alma ipucu |
|---|---|---|---|---|---|

Tablodan sonra **yürüyüş özeti** ekle — sadece durak ve imge çekirdeği, metin yok:

```
Yürüyüş özeti (1 dk):
1. Antre halısı — çatlayan tabak
2. Ayakkabılık — alev alan tere demeti
3. Koridor lambası — asılı kargo kolisi
...
```

Kullanıcı ezber kontrolünü bu özetle yapacak; metne bakmadan zinciri söyleyebiliyorsa iskele oturmuş demektir.

## Özel durumlar

**Listeler.** Metinde sıralanan şeyler varsa (isimler, sebepler, eşyalar) hepsini tek durağa koy ama **fiziksel bir dizi** yap: rafta yan yana, ipte asılı, merdivende basamak basamak. Sayıları için `ses-koprusu.md` çengel listesi.

**Tekrar eden replikler.** Aynı cümle birkaç kez geçiyorsa her geçişe farklı renk/boyut/ses ver. Ayrıca kaçıncı tekrar olduğunu çengel sayısıyla işaretle (ikinci "evet" → ikizler söylüyor).

**Şiir ve vezin.** Ölçülü metinlerde ritim zaten bir hafıza aracıdır — önce ritmi oturt, imgeyi sonra kur. Kafiyeli satır sonlarını duraklara *çift* olarak yerleştir (iki kafiyeli satır aynı durakta, birbirine bağlı iki nesne). Burada birebir ezber şart olduğu için aşağıdaki ek gramerini kullan.

**Sayılar ve tarihler.** Çengel listesiyle imgeye çevir, imgeyi birimin içine sok.

**Uzun monolog (5+ dakika).** Birden fazla odaya yay ve odalar arası geçişi metindeki **duygu dönüşüne** denk getir. Oyuncunun nefes aldığı yerler doğal oda sınırlarıdır.

## Görsel ek grameri (sadece birebir ezber gerekiyorsa)

Normalde ekleri kodlama — Türkçe'de kök doğru geldiğinde ek dilin kendisinden gelir ve ek kodlamak boşa yüktür. Ama şiir, vezin ya da "tam olarak bu kelime" istenen durumlarda tutarlı bir görsel dilbilgisi kur:

| Ek | İşlev | Görsel kural |
|---|---|---|
| -ler / -lar | çoğul | imge çoğalır, sürü ya da yığın olur |
| -de / -da | bulunma | imge bir kabın, kutunun İÇİNDE |
| -den / -dan | ayrılma | imge bir delikten DIŞARI fırlar |
| -e / -a | yönelme | imge bir hedefe doğru UÇAR, ok işareti |
| -i / -ı / -u / -ü | belirtme | üstüne spot ışığı düşer |
| -in / -ın | iyelik | imge birinin eline YAPIŞIK |
| -le / -ile | birliktelik | iki imge iple/kelepçeyle bağlı |
| -siz / -suz | yokluk | imgenin yeri boş, sadece çizgi silueti |
| -me / -ma | olumsuzluk | imge ters döner ya da üstünde çarpı |
| -di / -dı | görülen geçmiş | imge siyah-beyaz ve tozlu |
| -miş / -mış | duyulan geçmiş | imge konuşma balonunun içinde, dumanlı |
| -ecek / -acak | gelecek | imge inşaat halinde, iskeleli |
| -yor | şimdiki zaman | imge hareket halinde, arkasında bulanık iz |

Bu tabloyu bir kez kurduktan sonra **değiştirme** — tutarlılık, tablonun kendisinden daha önemlidir.
