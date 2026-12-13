#!/usr/bin/env python3
"""palace.json -> tek dosyalık gezilebilir 3D saray.
Kullanım: python3 build.py <palace.json> [cikti.html] [--artifact artifact.html]
palace.json yanındaki sahneler.js (ya da meta.sahneler listesindeki dosyalar) canlı sahne imgeleri olarak gömülür.
--artifact: claude.ai Artifact yayını için doctype/html/head/body etiketleri olmayan ikinci bir kopya yazar."""
import html as H, json, pathlib, re, shutil, subprocess, sys, tempfile

here = pathlib.Path(__file__).parent
args = sys.argv[1:]
art = None
if "--artifact" in args:
    i = args.index("--artifact"); art = pathlib.Path(args[i + 1]); del args[i:i + 2]
src = pathlib.Path(args[0])
out = pathlib.Path(args[1]) if len(args) > 1 else src.with_suffix(".html")
p = json.loads(src.read_text(encoding="utf-8"))
tpl = (here / "template.html").read_text(encoding="utf-8")

TUR = {"sokak", "sahil", "bahce", "ic", "sahne"}
ZAMAN = {"gunduz", "safak", "aksam", "gece"}
STIL = {"ahsap", "venedik", "tas", "tugla", "saray", "sade"}
ZEMIN = {"arnavut", "tahta", "terrazzo", "tas", "hali", "toprak", "cim", "kum"}

def names(start, end):
    """Motordaki bir kütüphane nesnesinin anahtar adları."""
    block = tpl[tpl.index(start):]
    block = block[:block.index(end)]
    return set(re.findall(r"^\s*(\w+)\([^)\n]*\)\{", block, re.M))

DEKOR = names("const D={", "/* ---------- Efektler")
EFEKT = names("const E={", "/* ---------- Mekânlar")
YER = names("const Y={", "Object.assign(Y,") | {"maske_vitrini", "sovale", "kafes", "askilik"}
OBJE = names("const B={", "const fallbackImg") | set(re.findall(r"^(\w+)\(c(?:,l)?\)\{", tpl, re.M))

# canlı sahne dosyaları
dosyalar = [src.parent / f for f in (p.get("meta") or {}).get("sahneler", [])]
if not dosyalar and (src.parent / "sahneler.js").exists(): dosyalar = [src.parent / "sahneler.js"]
parcalar, SAHNE = [], []
for f in dosyalar:
    kod = f.read_text(encoding="utf-8").rstrip()
    if kod and not kod.endswith(","): kod += ","
    if "</script" in kod.lower(): sys.exit(f"HATA: {f.name} içinde '</script' geçemez")
    if shutil.which("node"):
        with tempfile.TemporaryDirectory() as d:
            q = pathlib.Path(d) / "s.js"; q.write_text("({\n" + kod + "\n});\n", encoding="utf-8")
            c = subprocess.run(["node", "--check", str(q)], capture_output=True, text=True)
            if c.returncode: sys.exit(f"HATA: {f.name} sözdizimi:\n{c.stderr}")
    SAHNE += re.findall(r"^(\w+)\(c(?:,l)?\)\{", kod, re.M); parcalar.append(kod)
cakisan = sorted({n for n in SAHNE if n in OBJE or SAHNE.count(n) > 1})
if cakisan: sys.exit("HATA: sahne adı çakışıyor: " + ", ".join(cakisan))
OBJE |= set(SAHNE)

errors = []
rooms = p.get("rooms") or []
ids = [r.get("id") for r in rooms]
if len(ids) != len(set(ids)):
    errors.append("rooms: id'ler benzersiz olmalı")
for r in rooms:
    who = f"mekân {r.get('id')}"
    for k in ("id", "ad", "tur", "zaman"):
        if k not in r: errors.append(f"{who}: '{k}' eksik (atmosfer metinden çıkarılmalı)")
    for key, allowed in (("tur", TUR), ("zaman", ZAMAN), ("stil", STIL), ("zemin", ZEMIN)):
        if key in r and r[key] not in allowed: errors.append(f"{who}: bilinmeyen {key} '{r[key]}' (seçenekler: {', '.join(sorted(allowed))})")
    for key, allowed in (("dekor", DEKOR), ("efekt", EFEKT)):
        for v in r.get(key, []):
            if v not in allowed: errors.append(f"{who}: bilinmeyen {key} '{v}' (seçenekler: {', '.join(sorted(allowed))})")
loci = sorted(p.get("loci", []), key=lambda l: l.get("n", 0))
if [l.get("n") for l in loci] != list(range(1, len(loci) + 1)):
    errors.append("n alanları 1..N ardışık olmalı")
seq = []
for l in loci:
    if l.get("oda") not in ids: errors.append(f"lokus {l.get('n')}: bilinmeyen oda {l.get('oda')}"); continue
    seq.append(ids.index(l["oda"]))
    for k in ("yer", "metin", "kisa", "imge", "obje", "renk"):
        if k not in l: errors.append(f"lokus {l['n']}: '{k}' eksik")
if seq != sorted(seq):
    errors.append("lokuslar mekân sırasını izlemeli (geri dönülen yer için yeni bir mekân id'si aç)")
if errors:
    sys.exit("HATA:\n- " + "\n- ".join(errors))
for l in loci:
    if l["obje"] not in SAHNE: print(f"KALİTE: lokus {l['n']}: '{l['obje']}' hazır/donuk imge. sahneler.js içinde canlı sahne yaz (SKILL.md 'İmge kalitesi').")
    if l["yer"] not in YER: print(f"uyarı: lokus {l['n']}: bilinmeyen yer '{l['yer']}' (sade kaide kullanılacak)")
    for k in ("obje", "ek"):
        if k in l and l[k] not in OBJE: print(f"uyarı: lokus {l['n']}: bilinmeyen {k} '{l[k]}' (renkli taş kullanılacak)")
if any("konum" in l for l in loci):
    print("not: 'konum'/'yon' artık kullanılmıyor; eşyalar yolun ortasına otomatik dizilir.")

for l in loci:
    if l.get("obje") in SAHNE: l["sabit"] = True  # canlı sahne zemine göre kurulur; sınır kutusuyla kaydırma
data = json.dumps(p, ensure_ascii=False).replace("</", "<\\/")
page = tpl.replace("/*__SAHNELER__*/", "\n".join(parcalar)).replace("<title>Hafıza Sarayı</title>", f"<title>{H.escape(p['meta']['baslik'])}</title>").replace("__PALACE__", data)
out.write_text(page, encoding="utf-8")
print(f"yazıldı: {out}  ({len(loci)} lokus, {len(rooms)} mekân)")
if art:
    head, sep, tail = page.partition('<script type="application/json" id="palace">')
    head = re.sub(r"<!DOCTYPE html>\s*|</?html[^>]*>\s*|</?head>\s*|<body>\s*|<meta charset=[^>]*>\s*|<meta name=\"viewport\"[^>]*>\s*", "", head)
    tail = re.sub(r"\s*</body>\s*</html>\s*$", "\n", tail)
    art.parent.mkdir(parents=True, exist_ok=True)
    art.write_text(head + sep + tail, encoding="utf-8")
    print(f"yazıldı (artifact): {art}")
