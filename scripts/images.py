"""The page images of one volume: for the translators in the full size (krauss-arch-img beside the repository, not in git), and for the site
(docs/scans, 820 px wide, straight, without the margins).

  py -3.13 scripts/images.py 2 [1-60]        # volume, printed pages (default: every page of data/images.json). A page that is there is kept."""
import sys

from oskit import scans

from pieces import JUDAICA, ROOT, data

vol = int(sys.argv[1])
image = {int(k): v + 1 for k, v in data("images.json")[str(vol)].items()}               # oskit counts the images from 1
pages = [p for p in (scans.parse_pages(sys.argv[2]) if len(sys.argv) > 2 else image) if p in image]
source = scans.open_source(next(p for j in JUDAICA for p in [j / f"openseforim-scans/scans/krauss-archaeologie/talmudischearch{vol:02d}krau_jp2.zip"] if p.exists()))
site, full = ROOT / "docs/scans", next(j for j in JUDAICA if (j / "openseforim-scans").exists()) / "krauss-arch-img"
for i, p in enumerate(pages, 1):
    small, large = site / f"v{vol}-p{p:03}.jpg", full / f"v{vol}-p{p:03}.jpg"
    if small.exists() and large.exists():
        continue
    with source.open(image[p]) as img:
        img = img.convert("L")
        if not large.exists():
            img.save(large, "JPEG", quality=88)
        if not small.exists():
            scans.process(img, width=820)[0].save(small, "JPEG", quality=66, optimize=True, progressive=True)
    if i % 20 == 0 or i == len(pages):
        print(f"vol. {vol}: {i}/{len(pages)}", flush=True)
