#!/usr/bin/env python3
"""Hafıza sarayı dosyalarını ayrıştırır: durakları sırayla numaralandırır,
İşlenmişSaray/ klasöründeki frontmatter'lara bakarak hangi durakların dolu
olduğunu gösterir, aynı adı taşıyan ikiz durakları işaretler.

Çalışma klasörü şu yapıda varsayılır (yoksa yol elle verilebilir):

    EzberlenecekMetinler/   ham metinler
    HafızaSarayları/        saray dosyaları
    İşlenmişSaray/          üretilen ezber dosyaları

Kullanım:
    python saray.py                       # sarayları doluluklarıyla listele
    python saray.py Avcılar               # durakları numaralı listele
    python saray.py Avcılar --bos         # sadece boş durakları listele
    python saray.py Avcılar --ozet        # tek satır sayım
    python saray.py yol/Avcılar.md        # tam yol da kabul edilir
    python saray.py Avcılar --kok ~/Memory

Ayrıştırma kuralı: çocuğu olmayan her düğüm bir DURAKTIR. Çocuğu olan
düğüm gruptur (oda, bölge). Hem '### Oda / - Durak' biçimini hem de düz
girintili madde listesini okur.
"""

import argparse
import glob
import os
import re
import sys
import unicodedata

SARAY_DIR = "HafızaSarayları"
EZBER_DIR = "İşlenmişSaray"
METIN_DIR = "EzberlenecekMetinler"

# Yol gösteriminde atlanacak yapısal başlıklar
SKIP = {
    "yerler", "ezberlenecek", "bağlam", "baglam", "doluluk",
    "kullanım", "kullanim", "notlar", "saray",
}


def _norm(s):
    """macOS dosya adlarını NFD olarak saklayabildiği için karşılaştırmadan
    önce NFC'ye çevir — yoksa 'Avcılar' == 'Avcılar' sessizce False olur."""
    return unicodedata.normalize("NFC", str(s).strip().casefold())


def _ascii(s):
    """Türkçe harfleri ASCII'ye indirger — 'avcilar' da 'Avcılar' ile eşleşsin."""
    tr = str.maketrans("ıİşŞğĞüÜöÖçÇâîû", "iissgguuooccaiu")
    return _norm(s).translate(tr)


def _dir(kok, ad):
    p = os.path.join(kok, ad)
    return p if os.path.isdir(p) else None


def resolve_palace(arg, kok):
    """Saray adını ya da yolunu gerçek dosya yoluna çevirir."""
    if os.path.isfile(arg):
        return arg
    sdir = _dir(kok, SARAY_DIR) or kok
    for aday in (arg, arg + ".md"):
        p = os.path.join(sdir, aday)
        if os.path.isfile(p):
            return p
    hedef = _norm(os.path.splitext(arg)[0])
    adaylar = sorted(glob.glob(os.path.join(sdir, "*.md")))
    for p in adaylar:
        if _norm(os.path.splitext(os.path.basename(p))[0]) == hedef:
            return p
    for p in adaylar:
        if hedef in _norm(os.path.basename(p)):
            return p
    ah = _ascii(os.path.splitext(arg)[0])
    for p in adaylar:
        gov = _ascii(os.path.splitext(os.path.basename(p))[0])
        if gov == ah or ah in gov:
            return p
    return None


def parse_palace(path):
    """(numara, [üst_gruplar], ad) üçlülerinden oluşan sıralı durak listesi."""
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines()

    nodes = []
    cur_heading = 0

    for raw in lines:
        if not raw.strip():
            continue
        m = re.match(r"^(#{1,6})\s+(.*?)\s*$", raw)
        if m:
            cur_heading = len(m.group(1))
            nodes.append((cur_heading, m.group(2)))
            continue
        m = re.match(r"^(\s*)[-*+]\s+(.*?)\s*$", raw)
        if m:
            indent = len(m.group(1).replace("\t", "  "))
            depth = cur_heading + 1 + indent // 2
            name = re.sub(r"^\[[ xX]\]\s*", "", m.group(2))
            nodes.append((depth, name))

    duraklar = []
    stack = []

    for i, (depth, name) in enumerate(nodes):
        while stack and stack[-1][0] >= depth:
            stack.pop()
        nxt = nodes[i + 1][0] if i + 1 < len(nodes) else -1
        if nxt <= depth and _norm(name) not in SKIP:
            yol = [n for d, n in stack if d > 1 and _norm(n) not in SKIP]
            duraklar.append((len(duraklar) + 1, yol, name))
        stack.append((depth, name))

    return duraklar


def _frontmatter(path):
    try:
        with open(path, encoding="utf-8") as f:
            text = f.read()
    except OSError:
        return {}
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    if not m:
        return {}
    data = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            data[k.strip()] = v.strip().strip('"').strip("'")
    return data


def _ranges(spec):
    """'1-30, 45, 50-52' -> {1..30, 45, 50, 51, 52}"""
    out = set()
    for part in str(spec).replace(";", ",").split(","):
        part = part.strip()
        m = re.match(r"^(\d+)\s*[-–]\s*(\d+)$", part)
        if m:
            out.update(range(int(m.group(1)), int(m.group(2)) + 1))
        elif part.isdigit():
            out.add(int(part))
    return out


def occupancy(ezber_dir, saray_adi):
    """{durak_no: ezber_etiketi}. durum: arşiv olanlar boş sayılır."""
    dolu = {}
    if not ezber_dir or not os.path.isdir(ezber_dir):
        return dolu
    for p in sorted(glob.glob(os.path.join(ezber_dir, "*.md"))):
        fm = _frontmatter(p)
        if not fm.get("saray") or _norm(fm["saray"]) != _norm(saray_adi):
            continue
        if _norm(fm.get("durum", "")) == "arşiv":
            continue
        etiket = fm.get("metin") or os.path.splitext(os.path.basename(p))[0]
        for n in _ranges(fm.get("duraklar", "")):
            dolu[n] = etiket
    return dolu


def list_palaces(kok, ezber_dir):
    sdir = _dir(kok, SARAY_DIR)
    if not sdir:
        sys.exit(f"'{SARAY_DIR}' klasörü bulunamadı (kök: {os.path.abspath(kok)})")
    dosyalar = sorted(glob.glob(os.path.join(sdir, "*.md")))
    if not dosyalar:
        sys.exit(f"{sdir} içinde .md dosyası yok")
    print(f"Saraylar ({sdir}/):\n")
    for p in dosyalar:
        ad = os.path.splitext(os.path.basename(p))[0]
        d = parse_palace(p)
        dolu = occupancy(ezber_dir, ad)
        nokta = "." * max(2, 28 - len(ad))
        print(f"  {ad} {nokta} {len(d):3d} durak, "
              f"{len(dolu):3d} dolu, {len(d) - len(dolu):3d} boş")
    mdir = _dir(kok, METIN_DIR)
    if mdir:
        metinler = sorted(glob.glob(os.path.join(mdir, "*.md")))
        if metinler:
            print(f"\nMetinler ({mdir}/):\n")
            for p in metinler:
                print(f"  {os.path.splitext(os.path.basename(p))[0]}")


def main():
    ap = argparse.ArgumentParser(
        description="Hafıza sarayı durak listesi ve doluluk taraması")
    ap.add_argument("saray", nargs="?",
                    help="Saray adı ya da .md yolu. Boş bırakılırsa saraylar "
                         "ve metinler listelenir.")
    ap.add_argument("--kok", default=".",
                    help="Çalışma klasörü (varsayılan: bulunulan klasör)")
    ap.add_argument("--ezberler",
                    help=f"Ezber klasörü (varsayılan: {EZBER_DIR})")
    ap.add_argument("--bos", action="store_true", help="Sadece boş duraklar")
    ap.add_argument("--ozet", action="store_true", help="Sadece sayım satırı")
    args = ap.parse_args()

    kok = os.path.expanduser(args.kok)
    ezber_dir = (os.path.expanduser(args.ezberler) if args.ezberler
                 else _dir(kok, EZBER_DIR))

    if not args.saray:
        list_palaces(kok, ezber_dir)
        return

    path = resolve_palace(os.path.expanduser(args.saray), kok)
    if not path:
        sys.exit(f"Saray bulunamadı: {args.saray}\n"
                 "Mevcutları görmek için argümansız çalıştır.")

    saray_adi = os.path.splitext(os.path.basename(path))[0]
    duraklar = parse_palace(path)
    dolu = occupancy(ezber_dir, saray_adi)

    if args.ozet:
        print(f"{saray_adi}: {len(duraklar)} durak, {len(dolu)} dolu, "
              f"{len(duraklar) - len(dolu)} boş")
        return

    adlar = {}
    for no, _, ad in duraklar:
        adlar.setdefault(_norm(ad), []).append(no)

    print(f"# {saray_adi}  ({path})\n")
    for no, yol, ad in duraklar:
        if args.bos and no in dolu:
            continue
        tam = " > ".join(yol + [ad]) if yol else ad
        isaret = f"   [DOLU: {dolu[no]}]" if no in dolu else ""
        ikiz = ""
        if len(adlar[_norm(ad)]) > 1:
            digerleri = [str(x) for x in adlar[_norm(ad)] if x != no]
            ikiz = f"   (ikiz: {', '.join(digerleri)})"
        print(f"{no:3d}. {tam}{isaret}{ikiz}")

    print(f"\n— {len(duraklar)} durak, {len(dolu)} dolu, "
          f"{len(duraklar) - len(dolu)} boş")


if __name__ == "__main__":
    try:
        main()
    except BrokenPipeError:
        # '| head' gibi kısaltmalarda sessizce çık
        try:
            sys.stdout.close()
        except Exception:
            pass
