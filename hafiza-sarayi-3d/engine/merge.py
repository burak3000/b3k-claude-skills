#!/usr/bin/env python3
"""Birden çok sahne sarayını tek, baştan sona yürünen saraya birleştirir.
Kullanım: python3 merge.py <cikti.palace.json> <sahne1/palace.json> <sahne2/palace.json> ... [--baslik "Ad"]
Dosyaları oyun sırasıyla ver. Sahne adı meta.eser içindeki "· 1. Bölüm, 2. Sahne · konu" bölümünden okunur.
Sahneler arasına tiyatro perdesi konur; bölüm/perde numarası değişince "perde arası" geçidi olur."""
import json, pathlib, re, sys

args = sys.argv[1:]
baslik = "Birleşik Saray"
if "--baslik" in args:
    i = args.index("--baslik"); baslik = args[i + 1]; del args[i:i + 2]
out, files = pathlib.Path(args[0]), [pathlib.Path(a) for a in args[1:]]
buyuk = lambda s: s.replace("i", "İ").replace("ı", "I").upper()

rooms, loci, onceki_bolum, sahneler = [], [], None, []
for k, f in enumerate(files, 1):
    d = json.loads(f.read_text(encoding="utf-8"))
    parcalar = [p.strip() for p in d["meta"].get("eser", "").split("·")]
    ad = d["meta"].get("sahne_adi") or (parcalar[1] if len(parcalar) > 1 else d["meta"]["baslik"])
    konu = parcalar[2] if len(parcalar) > 2 else ""
    sayi = re.findall(r"\d+", ad)
    kisa = ".".join(sayi[:2]) if sayi else str(k)
    bolum = sayi[0] if len(sayi) > 1 else None
    yeni_bolum = onceki_bolum is not None and bolum != onceki_bolum
    onceki_bolum = bolum
    on = f"s{k}_"
    for i, r in enumerate(d["rooms"]):
        r = {**r, "id": on + r["id"], "ad": f"{kisa} · {r['ad']}"}
        r.pop("gecis", None)
        if i == 0:
            r["gecis"] = {"tur": "perde_arasi" if yeni_bolum else "perde", "yazi": buyuk(ad.replace(",", " ·")) + (f"\n{konu}" if konu else "")}
        rooms.append(r)
    yerel = sorted(d["loci"], key=lambda l: l["n"])
    for i, l in enumerate(yerel, 1):
        l = {**l, "n": len(loci) + 1, "oda": on + l["oda"], "sahne": f"{kisa} durak {i}/{len(yerel)}",
             "sahne_ad": f"{ad}" + (f" — {konu}" if konu else "")}
        if l.get("grup"): l["grup"] = on + str(l["grup"])
        loci.append(l)
    sahneler.append(kisa)

ilk = json.loads(files[0].read_text(encoding="utf-8"))["meta"]
data = {"meta": {"baslik": baslik, "eser": ilk.get("eser", "").split("·")[0].strip() + " · Bütün sahneler",
                 "metin_kaynagi": ilk.get("metin_kaynagi", ""), "rota": "Sahne sırası: " + " → ".join(sahneler) + ". Liste'den istediğin sahneye atla."},
        "rooms": rooms, "loci": loci}
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"yazıldı: {out}  ({len(files)} sahne, {len(loci)} lokus, {len(rooms)} mekân)")
