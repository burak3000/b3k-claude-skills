---
name: hafiza-sarayi-3d
description: Bir metni (replik, monolog, tiyatro sahnesi, şiir) içinde yürünebilen 3D hafıza sarayına dönüştürür; metnin mekânına uygun atmosferi kurar, palace.json yazar, Three.js motoruyla tek dosyalık HTML üretir (bilgisayar ve telefon). "3D saray", "sarayı görselleştir", "içinde gezeyim" denince kullan.
---

# Hafıza Sarayı 3D

Ezberlenecek bir metni, tarayıcıda (bilgisayar ve telefon) birinci şahıs gezilebilen bir 3D hafıza sarayına çevirir.
Mimari: **veri (palace.json) + motor (engine/template.html)**. Değişikliklerin çoğu yalnızca JSON düzenlemesidir.

## Değişmez kurallar

1. **Çevre metinden çıkar. Varsayılan mekân yoktur.** Venedik yalnız metin Venedik'te geçiyorsa kullanılır. `examples/` içindeki Shylock sarayının mekânlarını kopyalama.
2. **Eşyalar yolun ortasında durur.** Motor lokusları orta hatta otomatik dizer; kullanıcı istediği yandan geçer. `konum`, `yon`, `kapilar` alanları artık yoktur. Eşyaları sağa sola dağıtacak kod ekleme.
3. **Telefonda yürünebilir.** Sol alttaki yürüme kolu ve sürükleyerek bakma motorda hazırdır; bunları bozma.
4. **İmgeler sürekli görünür.** Bir duraktayken sıradaki durakların eşyası, imgesi ve tabelası da yerinde durur. İmgeleri yaklaşınca belirecek şekilde gizleme. Durakta kamera orta hattın biraz sağında durur ve sıradaki durak yandan görünür; bunu koru.

## Dosyalar

Skill klasörü (`~/.claude/skills/hafiza-sarayi-3d/`):
- `engine/template.html`: Three.js motoru (r170, CDN). `__PALACE__` yer tutucusu JSON ile doldurulur.
- `engine/build.py`: `python3 engine/build.py <palace.json> [cikti.html] [--artifact a.html]` doğrular ve HTML üretir.
- `examples/shylock.palace.json`: yalnız **şema** örneği (18 lokus, 3 mekân).

`engine/` yoksa dur ve kullanıcıya motor dosyalarını bu klasöre koymasını söyle; motoru ezbere yeniden yazmaya çalışma.

## İş akışı

1. **Metni böl ve imgeleri üret.** Varsa `hafiza-sarayi-ezber` skill'ini kullan: lokus başına tek nefeste ezberlenen 1 anlam parçası (~3–8 kelime; uzun replik birden çok lokus olur, bkz. "Uzun cümleleri bölme"), her biri için canlı, abartılı, hareketli bir imge. Metni kullanıcının dosyasından **birebir** al (elle yeniden yazma; mümkünse betikle çek ve kaynakla karşılaştır).
2. **Atmosferi metinden çıkar** (aşağıdaki bölüm). Her perde/sahne için mekân, zaman, doku, dekor ve efekti belirle.
3. **Her lokusu bir eşyaya oturt.** İmge metni, o eşyanın adını doğru söylemeli; imge eşyanın işleviyle bağlantılı olmalı.
4. **`palace.json` yaz**, kullanıcının çalışma klasörüne (ör. `MindPalaces/<eser>/<sahne>/palace.json`). Kullanıcı "her sahne ayrı" derse sahne başına ayrı klasör ve ayrı saray.
5. **Derle:** `python3 ~/.claude/skills/hafiza-sarayi-3d/engine/build.py palace.json saray.html`. Hataları düzelt, uyarıları (bilinmeyen eşya/imge) gider.
6. **Kontrol et** (aşağıda), sonra kullanıcıya aç. Değişiklik istenirse yalnız JSON'u düzenleyip yeniden derle.

## Uzun cümleleri bölme

Uzun cümle tek seferde ezberlenmez. Lokuslara yerleştirmeden **önce** her repliği ve cümleyi gözden geçir. Bu kural, `hafiza-sarayi-ezber` skill'indeki "bir birim = 1-3 cümle" ölçüsünden 3D sarayda önce gelir.

1. **Aday:** Söylenen kelime sayısı (parantez içi tarifler hariç) 9'u geçiyorsa mutlaka incele. 7–9 kelimede iki ayrı cümle ya da yan cümle varsa onu da incele.
2. **Mantık önce, uzunluk sonra.** Yalnız anlam sınırından kes: cümle sonu, yan cümle (virgül, -ip, -erek, ama, ve), soru→cevap, sıralanan öğeler, düşünce ya da duygu dönüşü. Tamlamayı, deyimi, özel adı ("Üç Horon Kilisesi"), fiil ile ona yapışık nesnesini ortadan bölme.
3. **Her parça gösterilebilmeli.** Parçanın kendi somut imgesi, eşyası ve eylemi olmalı; komşu parçanın imgesini tekrar etme. Çizilemiyorsa o kesimi yapma, komşusuyla birleştir.
4. **Boy:** parça ~3–8 kelime. 1–2 kelimelik kırıntı bırakma (güçlü, tek başına bir vurgu değilse).
5. **Metin birebir:** parçalar yan yana konunca özgün cümle aynen çıkmalı. Betikle karşılaştır.
6. **Bağla:** aynı repliğin parçalarına aynı `grup` değerini ver (ardışık `n`, aynı mekân). Motor kartta "Parça 2/3" gösterir, zeminde şerit çeker, son parçada repliğin tamamını açar. 2. ve sonraki parçaların `cue` alanı: `kendi sözün: «…önceki parçanın son kelimeleri»`.
7. Mantıklı bir kesim yeri yoksa bölme; lokusa `"bolunmez": true` yaz.

Örnek: «Abidin, bu böyle gitmez, / aylardır yatıyor Altı Numara / ne zaman göreceğiz şu hortumun şahlandığını?» → üç lokus: üstü çizili tabela · yatakta uyuyan "6" · şahlanan hortum.

## Atmosfer: sahne tarifinden mekâna

Önce metindeki **sahne tariflerini** oku: perde/bölüm başlığı altındaki parantezler, "(Işık değişir)", "(Gece, cumbada…)", dekor ve ses notları, kişilerin elindeki eşyalar. Her sahne için şu soruları cevapla:

| Soru | Alan |
|---|---|
| Açık hava mı, deniz kıyısı mı, bahçe mi, oda mı, boş sahnede tek ışık mı? | `tur` |
| Günün hangi saati? | `zaman` |
| Hangi dönem, hangi yapı, zengin mi yoksul mu? | `stil`, `renk` |
| Yerde ne var? | `zemin` |
| Metin hangi eşyaları anıyor? | `dekor` |
| Havada ne oluyor (yangın, kar, düğün, martı)? | `efekt` |

Sahne içinde yer, zaman ya da duygu değişirse (anıya dalma, yangın başlaması, başka odaya geçiş) **yeni bir mekân** aç. Aynı yere dönülürse yeni bir `id` ver (`konak`, `deniz`, `konak2`). Metin mekân söylemiyorsa repliklerin içeriğinden en makul yeri seç ve kullanıcıya bunun varsayım olduğunu söyle.

## palace.json şeması

```jsonc
{
  "meta": { "baslik": "...", "eser": "... · perde/sahne", "metin_kaynagi": "...", "rota": "...", "aralik": 7 },  // aralik: lokuslar arası metre (opsiyonel)
  "rooms": [ {                      // yürüyüş sırasıyla ardışık bölümler; uzunluk lokus sayısına göre kendiliğinden
    "id": "meyhane", "ad": "Kumkapı Meyhanesi",
    "tur": "sahil", "zaman": "aksam",               // zorunlu
    "stil": "ahsap", "zemin": "tahta", "renk": "#8a5a3a",
    "dekor": ["masa", "balik_agi", "kayik"], "efekt": ["marti"]
    // "gecis": { "tur": "perde", "yazi": "1. BÖLÜM · 2. SAHNE\nkonu" }  (merge.py ekler)
  } ],
  "loci": [ {
    "n": 1, "oda": "meyhane",                       // n ardışık; mekân sırasını izler
    "yer": "fici", "yer_ad": "Fıçılar",             // ortadaki eşya + görünen ad
    "metin": "replik parçası", "kisa": "kısa imge adı", "imge": "imgenin uzun tarifi",
    "cue": "partnerin son sözü (replik alma)", "eylem": "oyunculuk eylemi",   // opsiyonel, tiyatroda doldur
    "grup": "r4", "bolunmez": false,                 // opsiyonel: aynı repliğin parçaları / bölünemeyen uzun lokus
    "obje": "karafaki", "ek": "tabela", "ek_yazi": "ŞEREFE", "ek_renk": "#b3262d",  // ek: yanında ikinci imge
    "yazi": "tabela/nota/gazete imgesinin yazısı (\n ile satır)", "poz": "diz|kollar (insan imgesi)",
    "renk": "#e8f0ff", "olcek": 0.75, "animasyon": ["salın"], "mesafe": 3.0
  } ]
}
```

`kisa` en fazla ~22 karakter. `cue` hatırlama provasında da görünür; replik metnini sızdırma.

### Mekân seçenekleri

- `tur`: `sokak` (iki yanda cepheler) · `sahil` (solda cepheler, sağda deniz, kayıklar, uzakta kubbe/minare silueti) · `bahce` (ağaçlar, çim) · `ic` (duvarlar, tavan, pencereler) · `sahne` (kara perde, lokus üstünde spot)
- `zaman`: `gunduz` · `safak` · `aksam` · `gece`
- `stil`: `ahsap` (cumbalı, kafesli eski İstanbul evleri / ahşap oda) · `saray` (desenli duvar, kadife perde) · `sade` (badana, yoksul oda) · `tugla` · `tas` · `venedik`
- `zemin`: `arnavut` · `tahta` · `terrazzo` · `tas` · `hali` · `toprak` · `cim` · `kum`
- `renk`: duvar/cephe rengi (sahne türünde perde rengi)
- `dekor` (kenarlara sırayla dizilir): `saksi`, `fener`, `cesme`, `agac`, `kayik`, `balik_agi`, `masa`, `tulumba`, `sandik`, `sedir`, `yatak`, `mangal`, `sepet`, `komur`, `kus_kafesi`, `fici`, `davul`, `nota_sehpasi`, `raf`, `ayna`, `tablo`, `nazar`, `perde`, `lamba`; tavandan: `avize`, `fener_dizisi`, `bayrak`
- `efekt`: `yangin`, `kizil` (saçaklarda uyarı ışığı), `duman`, `kar`, `yagmur`, `konfeti`, `yaprak`, `marti`

### Eşya kütüphanesi (`yer`)

`direk`, `banco` (tezgâh), `vitrin`, `kuyu`, `cesme`, `kapi` (kemer), `portre` (şövale), `koltuk`, `masa`, `meyhane_masasi`, `bufe`, `somine`, `dikis`, `pencere` (kafesli paravan), `fici`, `silah` (askılık), `ayna` (boy aynası), `samdan`, `kursu`, `yazi_masasi`, `sandik`, `sehpa`, `yatak`, `kayik`, `mangal`, `tulumba_sandigi`, `nota_sehpasi`, `hastane` (yolun ortasında küçük hastane binası; adı `yer_yazi` ile, ör. `"YAŞAM\nHASTANESİ"`; `mesafe` ~4.6).
Komşu lokuslarda aynı eşyayı kullanma. Bilinmeyen `yer` sade kaideye düşer.

### İmge kütüphanesi (`obje`, `ek`)

Genel: `question`, `eye`, `handheart`, `coins`, `mask`, `scale`, `flame`, `bookflame`, `mirror`, `sword`, `skull`, `feather`, `fish`, `flask`, `breaddagger`, `sunsnow`, `needledrop`, `board`, `tabela`, `carpi`, `balon`, `yildiz`, `gunes`, `kivilcim`, `zzz`, `beyin`
İnsan ve beden: `insan`, `el`, `parmaklar`, `alkis`, `eller`, `pazu`, `kukla`
Eşya: `keman`, `nota`, `mendil`, `mektup`, `gazete`, `yatak`, `kase`, `cuval`, `ev`, `ikiev`, `ustura`, `entari`, `don`, `cay`, `battaniye`, `seker`, `karafaki`, `davul`, `sandik`, `boru`, `eldiven`, `muz`, `kordon`
Mekân ve olay: `kilisecami`, `deniz`, `eyfel`, `tulumba`, `hortum`

Bilinmeyen `obje` renkli taşa düşer. Metnin anahtar nesnesi listede yoksa **motora ekle** (aşağıda); taşla bırakma.

### Animasyonlar

`dön`, `süzül`, `salın`, `nabız`, `titre`, `bak` (kameraya döner), `damla` (düşer; masa üstü imgede kullanma), `birleş`, `yaz`.

## Bütün oyunu tek sarayda birleştirme

Kullanıcı sahnelerin hepsini art arda yürümek isterse sahne saraylarını elle kopyalama; birleştir:

```bash
python3 ~/.claude/skills/hafiza-sarayi-3d/engine/merge.py butun/palace.json 1-1/palace.json 1-2/palace.json ... --baslik "Eser Bütün Oyun"
```

Dosyaları **oyun sırasıyla** ver (1-10, 1-2'den sonra gelir). Her `meta.eser` "Eser · 1. Bölüm, 2. Sahne · konu" biçiminde olsun. Motor sahneleri yaklaşınca açılan tiyatro perdesiyle ayırır (`rooms[].gecis`: `perde`; bölüm/perde değişiminde `perde_arasi`), sahne adını ekranda gösterir, Liste sahne başlıklıdır. Birleşik dosyayı elle düzenleme: sahne sarayını düzelt, yeniden birleştir.

## Kontrol

- Derleme uyarısız bitmeli.
- Tarayıcıda aç (yerel sunucuyla; internet gerekir). Konsolda hata olmamalı.
- `window.__saray.goTo(i); window.__saray.snap()` kamerayı anında i. lokusa taşır. Birkaç lokusun görüntüsünü al: atmosfer metne uyuyor mu, imge görünüyor mu, kart doğru numarayı gösteriyor mu?
- Dar (telefon) görünümde yürüme kolu görünmeli ve eşyanın iki yanından geçilebilmeli.

## Gezinti (kullanıcıya anlatmak için)

Üç mod: **Rehberli tur** (Sonraki/Önceki; kamera eşyaların yanından geçerek yürür), **Hatırlama provası** (önce sen söyle, Göster/Boşluk, Bildim/Takıldım) ve **Serbest gezinti**.
Bilgisayar: WASD + fare, Shift koşar, N/P lokus, L liste. Telefon: sol alttaki daireyle yürü, ekranı sürükleyerek bak, kartın düğmeleriyle ilerle.
Telefonda dosyayı doğrudan açmak çoğu zaman çalışmaz; kullanıcı telefonda çalışacaksa sarayı claude.ai Artifact olarak yayınla (`--artifact` çıktısını kullan; sayfa özel kalır). Skorlar localStorage'da, cihaz başına tutulur.

## Genişletme (kod gerektiren işler)

`engine/template.html` içinde:
- **Yeni imge:** `Object.assign(B,{...})` bloğuna `ad(renk,lokus){... return group}`. Yaklaşık 1.4 birimlik kutuya sığdır. Animasyon hedefi parçaysa `g.userData.target` ata.
- **Yeni eşya:** `const Y={...}` içine `ad(){... return {g, at:[x,y,z], mod:'ustune'|'orta', isik:[x,y,z,renk,güç,menzil]}}`. Ön yüz +z; genişlik en çok ~2.4 m (iki yanından geçilsin). `ustune` imgenin tabanını `at` noktasına oturtur; `orta` ortalar.
- **Yeni dekor / efekt:** `const D={...}` / `const E={...}`. Dekor ön yüzü +z; derinliği ~1 m'yi geçmesin.
- **Yeni mekân türü ya da dönem dokusu** (uzay gemisi, orman, modern ofis…): `ZAMAN`, `presetOf`, `outdoor`/`interior` ve `ZEMIN` bölümlerine ekle; `build.py` içindeki izinli değer listelerini güncelle.
- Işıklar için `light` ekleme; `anchor(x,y,z,renk,güç,menzil,titrek)` kullan (sabit sayıda ışık havuzu, telefonda hız için).

Yeni eklemeler genel amaçlıysa skill motoruna yaz ki sonraki sarayda da kullanılsın.

## Notlar

- Motor three.js'i ve Google Fonts'u CDN'den yükler: internet gerekir.
- Telifli çevirilerin metnini kendiliğinden üretme; kullanıcının kendi metnini kullan.
