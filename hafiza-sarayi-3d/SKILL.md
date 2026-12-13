---
name: hafiza-sarayi-3d
description: Bir metni (replik, monolog, tiyatro sahnesi, şiir) içinde yürünebilen 3D hafıza sarayına dönüştürür; her durağa akılda kalıcı, absürt, hareketli bir 3D olay sahnesi yazar, metnin mekânına uygun atmosferi kurar, Three.js motoruyla tek dosyalık HTML üretir (bilgisayar ve telefon). "3D saray", "sarayı görselleştir", "içinde gezeyim", "bu durağı daha akılda kalıcı yap" denince kullan.
---

# Hafıza Sarayı 3D

Ezberlenecek bir metni, tarayıcıda (bilgisayar ve telefon) birinci şahıs gezilebilen bir 3D hafıza sarayına çevirir.
Mimari: **veri (palace.json) + canlı sahneler (sahneler.js) + motor (engine/template.html)**.
Sarayın değeri imgelerdedir. Hazır kütüphaneden bir simge seçip durağa koymak saray kurmak sayılmaz: **her lokus için `sahneler.js` içinde o repliğe özel, canlı bir olay sahnesi yazılır.**

## Değişmez kurallar

1. **Çevre metinden çıkar. Varsayılan mekân yoktur.** Venedik yalnız metin Venedik'te geçiyorsa kullanılır. `examples/` içindeki Shylock sarayının mekânlarını kopyalama.
2. **Sahneler ve eşyalar yolun ortasında durur.** Motor lokusları orta hatta otomatik dizer; kullanıcı istediği yandan geçer. `konum`, `yon`, `kapilar` alanları artık yoktur. Eşyaları sağa sola dağıtacak kod ekleme.
3. **Telefonda yürünebilir.** Sol alttaki yürüme kolu ve sürükleyerek bakma motorda hazırdır; bunları bozma.

## İmge kalitesi (en önemli bölüm)

Donuk imge unutulur. Her durak, birkaç saniyede olup biten **şaşırtıcı bir olay** olmalı.

### Her durakta olması gerekenler

1. **Ses köprüsü.** Repliğin ilk ya da en kaygan kelimesi görülebilir bir nesneye/kişiye dönüşür: "neyi kurtarıyor" → suda boğulan **ney**; "oldu bittiye" → makinenin tepesinde zıplayan dev **bit**; "severiz biz" → elde kunduracı **bizi**; "bunu da mı" → **dam** üstündeki sürpriz kutu; "aptala malum" → **hunili deli**.
2. **Bir olay: neden → patlama → tepki.** Duran nesne değil; biri bir şey yapar, bir şey olur, biri tepki verir. Döngü 4–10 sn: sakin başlangıç, doruk, sonuç.
3. **Abartı, absürtlük, şok.** Sekiz kollu amca; içi bomboş dev kafa ve içinden kaçan kuş; bir saniyede kılık değiştiren makine; küre çatlayıp cam saçılması; sönen can simidi. Dev ölçek, dönüşüm, patlama, uçma, sönme, tutuşma. (Yaralanma ve kan gösterme; çocukları tehlikede gösterme.)
4. **İnsanlar ve yüzler.** Soyut simge yerine eklemli, mimikli kişiler. Partner ya da replik alma sahibi mümkünse sahnededir. Konuşan "sen"sin; aynı kişiye bütün saray boyunca aynı kıyafeti ver. Gerekirse başının üstüne isim levhası.
5. **Oyunculuk eylemi bedende.** `eylem` alanındaki fiil figürün hareketinde görünür (çırpınmak → tepinen, göğsünü döven kişi).
6. **Replik alma bağı.** Sahne, partnerin son sözünden doğar ("Kirven benim" → KİRVE yazılı simit).

### Yasaklar

- Soru işareti, tabela, çarpı, yıldız gibi **simge + yazı** ile geçiştirmek.
- Repliğin tamamını ya da çoğunu sahneye yazmak (hatırlama provasını bozar). Yalnız 1 kısa çapa kelime serbest (HAZIR, BİTTİ, KİRVE).
- Arkada işlevsiz eşya, mobilya, ayna, kaide. Her parça olaya katılır; katılmıyorsa kaldır. Sahneli duraklarda `yer: "yerde"` kullan.
- Komşu duraklarda aynı numara (ardışık iki şut, iki kukla, iki yangın). Aynı ses köprüsü tekrar edecekse ayırt edici bir fark ver (eksili ney / damatlı ney / boğulan ney).
- `kisa` etiketinde repliği başka sözlerle anlatmak ("edersiniz" yerine "hazırlarsınız" yazma): yanlış kelime ezberletir.

### Yazmadan önce öz denetim

Her durak için bir satırlık taslak çıkar: `replik | ses köprüsü | olay | tepki`. Sonra sor: Bunu bir kez gören yarın hatırlar mı? İmgeden repliğin ilk kelimesine dönülebiliyor mu? Komşusundan ayrışıyor mu? "Hayır" varsa kod yazmadan değiştir. Varsa `hafiza-sarayi-ezber` skill'ini köprüler için kullan.

Kullanıcı bir durağı beğenmez ya da "öneri ver" derse: 3–4 farklı olay öner (her birinde güçlü yanı), birini tavsiye et, seçimini bekle. Belirli nesne/kişi isterse aynen koy; "başka obje kalmasın" derse hepsini kaldır. Fotoğraf verirse kıyafet ve duruşu 3D figüre çevir; fotoğrafı sayfaya gömme.

Uzun metinde (20+ durak) sahne sahne, 8–15 duraklık gruplar halinde ilerle; her grubu derle, kontrol et, kullanıcıya göster. Her durak bitmeden sarayın "hazır" olduğunu söyleme; kalan sayıyı belirt. Büyük değişiklikten önce çalışan sürümü yedekle.

## Canlı sahne yazımı (`sahneler.js`)

`palace.json` ile aynı klasöre koy (ya da `meta.sahneler: ["a.js","b.js"]`). Her giriş bir imgedir ve virgülle biter:

```js
boskafa(c,l){const g=new THREE.Group();
  const ar=adam('takim'); ar.g.position.set(.7,0,.2); ar.g.rotation.y=-.9; g.add(ar.g);
  /* ...nesneler... */
  dongu(g,5.6,(s,t)=>{ /* s: döngü saniyesi; pozları HER karede baştan ata */ });
  return g;},
```

Lokusta `"yer":"yerde","obje":"boskafa","olcek":1.0` ver; `animasyon` gerekmez.

**Araçlar** (motorda hazır):
- `adam(tip)` → `{g,govde,kafa,goz,bacak,kol(sol,sag),agiz(n),pat(n)}`; tip: `takim`, `bey` (fesli, sakallı), `isci`, `onluklu`, `kadin` ya da özel renk nesnesi
- `dongu(g,T,poz)`: ziyaretçi gelince olay baştan oynar
- `isimEt(ad,x,y,z)`, `levha(satirlar,en,boy,zemin,renk,px,cerceve)`, `alev()`
- `uzatM(mesh,a,b)` (kol, ip, direk germe), `isil(renk,k)`, `duz(renk,saydamlik)`, `yum(u)`
- Şekiller: `M, bx, cy, S, Co, To, G, star, hand, mat, glow, tex, brass(), W` ve `B.<hazır imge>(renk)`

**Yerleşim:** ayak y=0, ön yüz +z; x −1.8…1.7, yükseklik ≤ 2.7 m. Kamera biraz sağdan bakar ve alt kısmı kart örter: önemli şeyi y>0.4'te tut, öndeki figür arkadakinin yüzünü kapatmasın. Ana olay büyük olsun.

**Tuzaklar:**
- Canlı sahne zemine sabittir (y=0 zemin; motor kaydırmaz). Kadraj `s=0` anındaki sınır kutusundan hesaplanır: negatif zamandan hesaplanan bir parçacık bakışı bozar (süreyi `Math.max(0,…)` ile kırp), boy 1 silindirleri (`uzatM`) ilk pozda yerleştir.
- `light` ekleme; parlaklık için `duz`/`isil`.
- Koyu nesneler karanlık odada kaybolur: `isil` kullan. Saydam küre/cam için `depthWrite:false`.

Tam örnek: `examples/canli/` (palace.json + sahneler.js). Kalıbı öğrenmek içindir; sahnelerini kopyalama.

## Dosyalar

Skill klasörü (`~/.claude/skills/hafiza-sarayi-3d/`):
- `engine/template.html`: Three.js motoru (r170, CDN) + canlı sahne araçları.
- `engine/build.py`: `python3 engine/build.py <palace.json> [cikti.html] [--artifact a.html]` doğrular, `sahneler.js`'i gömer, HTML üretir.
- `examples/canli/`: canlı sahneli örnek. `examples/shylock.palace.json`: yalnız **şema** örneği (imgeleri eski tarz; kalite örneği alma).

`engine/` yoksa dur ve kullanıcıya motor dosyalarını bu klasöre koymasını söyle; motoru ezbere yeniden yazmaya çalışma.

## İş akışı

1. **Metni böl.** Lokus başına 1 anlam birimi (~4–15 kelime; diyalogda 1 replik). Metni kullanıcının dosyasından **birebir** al (mümkünse betikle çek ve karşılaştır).
2. **İmge taslağı** çıkar ve öz denetimden geçir ("İmge kalitesi").
3. **Atmosferi metinden çıkar** (aşağıda).
4. **`palace.json` ve `sahneler.js` yaz**, kullanıcının çalışma klasörüne (ör. `MindPalaces/<eser>/<sahne>/`). `imge` metni ekranda olanı anlatsın.
5. **Derle:** `python3 ~/.claude/skills/hafiza-sarayi-3d/engine/build.py palace.json saray.html`. Hataları, uyarıları ve `KALİTE:` satırlarını gider.
6. **Her durağı gözle kontrol et** (aşağıda), sonra kullanıcıya aç.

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
  } ],
  "loci": [ {
    "n": 1, "oda": "meyhane",                       // n ardışık; mekân sırasını izler
    "yer": "fici", "yer_ad": "Fıçılar",             // ortadaki eşya + görünen ad
    "metin": "replik parçası", "kisa": "kısa imge adı", "imge": "imgenin uzun tarifi",
    "cue": "partnerin son sözü (replik alma)", "eylem": "oyunculuk eylemi",   // opsiyonel, tiyatroda doldur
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

### Eşya (`yer`) ve hazır imgeler

Varsayılan `yer: "yerde"` (eşyasız; sahne her şeyi kendisi kurar). Hazır eşyalar yalnız olayın parçasıysa: `direk`, `banco`, `vitrin`, `kuyu`, `cesme`, `kapi`, `portre`, `koltuk`, `masa`, `meyhane_masasi`, `bufe`, `somine`, `dikis`, `pencere`, `fici`, `silah`, `ayna`, `samdan`, `kursu`, `yazi_masasi`, `sandik`, `sehpa`, `yatak`, `kayik`, `mangal`, `tulumba_sandigi`, `nota_sehpasi`.
Hazır imgeler (`B` içinde: `keman`, `ustura`, `davul`, `entari`, `ev`, `mektup` …) tek başına durak imgesi yapılmaz; sahne içinde `B.davul('#b3262d')` diye parça olarak kullanılır.

## Kontrol

- Derleme uyarısız ve `KALİTE` satırı olmadan bitmeli.
- Tarayıcıda aç (yerel sunucuyla; internet gerekir). Konsolda hata olmamalı.
- `window.__saray.goTo(i); window.__saray.snap()` kamerayı anında i. lokusa taşır. **Her yeni sahnenin** doruk anında ekran görüntüsü al (birkaç saniye bekle): olay anlaşılıyor mu, kadraj doğru mu, köprü nesnesi seçiliyor mu? Beğenmediğini düzeltmeden teslim etme.
- Dar (telefon) görünümde yürüme kolu görünmeli ve eşyanın iki yanından geçilebilmeli.

## Gezinti (kullanıcıya anlatmak için)

Üç mod: **Rehberli tur** (Sonraki/Önceki; kamera eşyaların yanından geçerek yürür), **Hatırlama provası** (önce sen söyle, Göster/Boşluk, Bildim/Takıldım) ve **Serbest gezinti**.
Bilgisayar: WASD + fare, Shift koşar, N/P lokus, L liste. Telefon: sol alttaki daireyle yürü, ekranı sürükleyerek bak, kartın düğmeleriyle ilerle.
Telefonda dosyayı doğrudan açmak çoğu zaman çalışmaz; kullanıcı telefonda çalışacaksa sarayı claude.ai Artifact olarak yayınla (`--artifact` çıktısını kullan; sayfa özel kalır). Skorlar localStorage'da, cihaz başına tutulur.

## Genişletme (kod gerektiren işler)

`engine/template.html` içinde:
- **Yeni imge:** motoru değil sarayın `sahneler.js` dosyasını düzenle.
- **Yeni eşya:** `const Y={...}` içine `ad(){... return {g, at:[x,y,z], mod:'ustune'|'orta', isik:[x,y,z,renk,güç,menzil]}}`. Ön yüz +z; genişlik en çok ~2.4 m (iki yanından geçilsin). `ustune` imgenin tabanını `at` noktasına oturtur; `orta` ortalar.
- **Yeni dekor / efekt:** `const D={...}` / `const E={...}`. Dekor ön yüzü +z; derinliği ~1 m'yi geçmesin.
- **Yeni mekân türü ya da dönem dokusu** (uzay gemisi, orman, modern ofis…): `ZAMAN`, `presetOf`, `outdoor`/`interior` ve `ZEMIN` bölümlerine ekle; `build.py` içindeki izinli değer listelerini güncelle.
- Işıklar için `light` ekleme; `anchor(x,y,z,renk,güç,menzil,titrek)` kullan (sabit sayıda ışık havuzu, telefonda hız için).

Genel amaçlı yeni araçları (kişi tipi, efekt) skill motoruna yaz ki sonraki sarayda da kullanılsın.

## Notlar

- Motor three.js'i ve Google Fonts'u CDN'den yükler: internet gerekir.
- Telifli çevirilerin metnini kendiliğinden üretme; kullanıcının kendi metnini kullan.
