#!/usr/bin/env python3
"""Fetch official company logo assets from public company/institution sites.

The script intentionally uses official domains rather than generic logo APIs.
It parses the public homepage for image assets whose filename, alt text, class,
or id suggests a logo, downloads the best candidate, and records provenance.
"""

from __future__ import annotations

import argparse
import json
import mimetypes
import re
import sys
import urllib.parse
from html.parser import HTMLParser
from pathlib import Path
from typing import Iterable

import requests
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
LOGO_DIR = ROOT / "assets" / "img" / "company-logos"
MANIFEST_PATH = ROOT / "scripts" / "company_logo_sources.json"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125 Safari/537.36"
    )
}

COMPANY_DOMAINS = {
    "abbvie": "abbvie.com",
    "johnson-johnson": "jnj.com",
    "otsuka-pharmaceutical": "otsuka-us.com",
    "alto-neuroscience": "altoneuroscience.com",
    "massachusetts-general-hospital": "massgeneral.org",
    "astrazeneca": "astrazeneca.com",
    "pfizer": "pfizer.com",
    "takeda": "takeda.com",
    "tanta-university": "tanta.edu.eg",
    "ataibeckley": "atai.com",
    "axsome-therapeutics": "axsome.com",
    "bausch-health": "bauschhealth.com",
    "compass-pathways": "compasspathways.com",
    "cspc-pharmaceutical-group": "cspc.com.hk",
    "cybin": "cybin.com",
    "definium-therapeutics-mindmed": "mindmed.co",
    "eli-lilly": "lilly.com",
    "gsk": "gsk.com",
    "gate-neurosciences": "gateneuro.com",
    "mclean-hospital": "mcleanhospital.org",
    "neurorx": "neurorx.com",
    "sage-therapeutics": "sagerx.com",
    "servier": "servier.com",
    "supernus-pharmaceuticals": "supernus.com",
    "tonix-pharmaceuticals": "tonixpharma.com",
    "university-of-british-columbia": "ubc.ca",
    "acadia-pharmaceuticals": "acadia.com",
    "afasci-inc": "afasci.com",
    "ain-shams-university": "asu.edu.eg",
    "almatica-pharmaceuticals": "almatica.com",
    "amsterdam-umc": "amsterdamumc.org",
    "angelini-pharma": "angelinipharma.com",
    "autobahn-therapeutics": "autobahntx.com",
    "biolite-inc": "biolitec.com",
    "biohaven-therapeutics": "biohaven.com",
    "boehringer-ingelheim": "boehringer-ingelheim.com",
    "brii-biosciences": "briibio.com",
    "centre-for-addiction-and-mental-health": "camh.ca",
    "clexio-biosciences": "clexio.com",
    "copenhagen-vibe-frokjaer": "ku.dk",
    "denovo-biopharma": "denovobiopharma.com",
    "develco-pharma": "develco.ch",
    "draig-therapeutics": "draigtx.com",
    "eleusis-therapeutics": "eleusisltd.com",
    "emory-university": "emory.edu",
    "fabre-kramer-pharmaceuticals": "fabrekramer.com",
    "gh-research": "ghres.com",
    "gilgamesh-pharmaceuticals": "gilgameshpharmaceutical.com",
    "goteborg-university": "gu.se",
    "hangzhou-phecdamed": "phecdamed.com",
    "jiangsu-nhwa-pharmaceutical": "nhwa-group.com",
    "kanghong-pharmaceutical": "cnkh.com",
    "lb-pharmaceuticals": "lbpharma.us",
    "lipocine-inc": "lipocine.com",
    "lupin-pharmaceuticals": "lupin.com",
    "luye-pharma-group": "luye.cn",
    "mount-sinai-hospital-de-clinicas-de-porto-alegre": "mountsinai.org",
    "nyu-langone-health": "nyulangone.org",
    "nanjing-minova-pharmaceutical": "minovapharma.com",
    "national-institute-of-mental-health": "nimh.nih.gov",
    "naurex-allergan": "abbvie.com",
    "neumora-therapeutics": "neumoratx.com",
    "new-york-state-psychiatric-institute": "nyspi.org",
    "novartis": "novartis.com",
    "ono-pharmaceutical": "ono-pharma.com",
    "osmotica-pharmaceutical": "avionrx.com",
    "philipps-university-marburg": "uni-marburg.de",
    "pierre-fabre": "pierre-fabre.com",
    "praxis-precision-medicines": "praxismedicines.com",
    "relmada-therapeutics": "relmada.com",
    "reunion-neuroscience": "reunionneuro.com",
    "seaport-therapeutics": "seaporttx.com",
    "seelos-therapeutics": "seelostherapeutics.com",
    "sichuan-purity-pharmaceutical": "puritypharma.com",
    "sirtsei-pharmaceuticals": "sirtseipharma.com",
    "stanford-academic-consortia": "stanford.edu",
    "sumitomo-pharma": "sumitomo-pharma.com",
    "sun-pharmaceutical-industries": "sunpharma.com",
    "sunshine-lake-pharma": "sunshinelakepharma.com",
    "suven-life-sciences": "suven.com",
    "tasly-pharmaceutical-group": "tasly.com",
    "unity-health-toronto": "unityhealth.to",
    "universidade-federal-do-rio-grande-do-norte": "ufrn.br",
    "universiteit-antwerpen": "uantwerpen.be",
    "university-of-sao-paulo": "usp.br",
    "university-of-texas-health-science-center-houston": "uth.edu",
    "university-of-utah": "utah.edu",
    "usona-institute": "usonainstitute.org",
    "va-marianne-goodman": "va.gov",
    "validus-pharmaceuticals": "validuspharma.com",
    "vanda-pharmaceuticals": "vandapharma.com",
    "viatris": "viatris.com",
    "vigonvita-life-sciences": "vigonvita.com",
    "vistagen-therapeutics": "vistagen.com",
    "women-s-college-hospital": "womenscollegehospital.ca",
    "xenon-pharmaceuticals": "xenon-pharma.com",
    "yale-university": "yale.edu",
    "zhejiang-huahai-pharmaceutical": "huahaipharm.com",
}

BAD_TERMS = (
    "favicon", "apple-touch", "icon-", "icon_", "search", "menu", "close",
    "arrow", "social", "facebook", "twitter", "linkedin", "instagram",
    "youtube", "flag", "globe", "divider", "spinner", "loader", "seal",
    "hero", "banner", "photo", "image", "video", "thumbnail", "people",
    "homepage", "background", "texture",
)
GOOD_TERMS = ("logo", "brand", "wordmark", "logotype")
IMAGE_EXTS = (".svg", ".png", ".webp", ".jpg", ".jpeg")


class AssetParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.assets: list[dict[str, str]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attrs_d = {k.lower(): v or "" for k, v in attrs}
        if tag in {"img", "source"}:
            for key in ("src", "data-src", "data-lazy-src", "srcset", "data-srcset"):
                value = attrs_d.get(key)
                if value:
                    self.assets.append({"tag": tag, "url": first_srcset_url(value), **attrs_d})
        elif tag == "link":
            href = attrs_d.get("href", "")
            if href:
                self.assets.append({"tag": tag, "url": href, **attrs_d})


def first_srcset_url(value: str) -> str:
    return value.split(",")[0].strip().split()[0]


def absolute_url(base: str, value: str) -> str:
    return urllib.parse.urljoin(base, value.strip())


def homepage_urls(domain: str) -> Iterable[str]:
    yield f"https://www.{domain}/"
    yield f"https://{domain}/"
    yield f"http://www.{domain}/"
    yield f"http://{domain}/"


def fetch_homepage(domain: str) -> tuple[str, str]:
    errors = []
    for url in homepage_urls(domain):
        try:
            response = requests.get(url, headers=HEADERS, timeout=15)
            response.raise_for_status()
            if "text/html" in response.headers.get("content-type", ""):
                return response.url, response.text
        except requests.RequestException as error:
            errors.append(f"{url}: {error}")
    raise RuntimeError("; ".join(errors[-2:]))


def asset_score(asset: dict[str, str], company_name: str) -> int:
    haystack = " ".join(str(v) for v in asset.values()).lower()
    score = 0
    if any(term in haystack for term in GOOD_TERMS):
        score += 60
    if "logo" in (asset.get("alt") or "").lower():
        score += 35
    if "logo" in (asset.get("class") or "").lower():
        score += 25
    if "logo" in (asset.get("id") or "").lower():
        score += 25
    for token in re.findall(r"[a-z0-9]+", company_name.lower()):
        if len(token) > 3 and token in haystack:
            score += 5
    if any(term in haystack for term in BAD_TERMS):
        score -= 80
    width = intish(asset.get("width", ""))
    height = intish(asset.get("height", ""))
    if width and height:
        if width <= 48 and height <= 48:
            score -= 60
        if width >= 80 or height >= 60:
            score += 10
        if width > height * 1.8:
            score += 10
    path = urllib.parse.urlparse(asset.get("url", "")).path.lower()
    if path.endswith(".svg"):
        score += 8
    if path.endswith((".png", ".webp")):
        score += 5
    return score


def intish(value: str) -> int | None:
    match = re.search(r"\d+", value or "")
    return int(match.group(0)) if match else None


def extension_for(url: str, content_type: str, body: bytes) -> str:
    if body.lstrip().startswith(b"<svg") or "svg" in content_type:
        return ".svg"
    ext = Path(urllib.parse.urlparse(url).path).suffix.lower()
    if ext in IMAGE_EXTS:
        return ext
    guessed = mimetypes.guess_extension(content_type.split(";")[0].strip())
    return ".jpg" if guessed == ".jpe" else (guessed or ".png")


def validate_image(body: bytes, ext: str) -> tuple[int, int]:
    if ext == ".svg":
        text = body[:2000].decode("utf-8", errors="ignore")
        viewbox = re.search(r"viewBox=[\"']\s*[-.\d]+\s+[-.\d]+\s+([.\d]+)\s+([.\d]+)", text)
        if viewbox:
            return int(float(viewbox.group(1))), int(float(viewbox.group(2)))
        width = intish(re.search(r"width=[\"']([^\"']+)", text).group(1)) if re.search(r"width=[\"']([^\"']+)", text) else None
        height = intish(re.search(r"height=[\"']([^\"']+)", text).group(1)) if re.search(r"height=[\"']([^\"']+)", text) else None
        return width or 100, height or 40
    from io import BytesIO

    with Image.open(BytesIO(body)) as im:
        return im.size


def choose_logo(slug: str, name: str, domain: str) -> dict[str, object]:
    base_url, html = fetch_homepage(domain)
    parser = AssetParser()
    parser.feed(html)
    candidates = []
    for asset in parser.assets:
        raw_url = asset.get("url", "")
        if not raw_url or raw_url.startswith("data:"):
            continue
        url = absolute_url(base_url, raw_url)
        asset["url"] = url
        score = asset_score(asset, name)
        if score <= 0:
            continue
        candidates.append((score, asset))
    candidates.sort(key=lambda item: item[0], reverse=True)

    errors = []
    for score, asset in candidates[:10]:
        url = str(asset["url"])
        try:
            response = requests.get(url, headers=HEADERS, timeout=20)
            response.raise_for_status()
            body = response.content
            content_type = response.headers.get("content-type", "")
            ext = extension_for(response.url, content_type, body)
            width, height = validate_image(body, ext)
            if width < 45 and height < 45:
                continue
            if ext != ".svg" and len(body) > 120_000 and width > 700 and height > 450:
                continue
            LOGO_DIR.mkdir(parents=True, exist_ok=True)
            for old in LOGO_DIR.glob(slug + ".*"):
                old.unlink()
            output_path = LOGO_DIR / f"{slug}{ext}"
            output_path.write_bytes(body)
            return {
                "slug": slug,
                "name": name,
                "domain": domain,
                "homepage_url": base_url,
                "source_url": response.url,
                "path": str(output_path.relative_to(ROOT)).replace("\\", "/"),
                "score": score,
                "width": width,
                "height": height,
                "status": "downloaded",
            }
        except Exception as error:  # noqa: BLE001 - keep going across candidates
            errors.append(f"{url}: {error}")
    raise RuntimeError("; ".join(errors[-3:]) or "no usable candidate")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int)
    parser.add_argument("--only", help="Comma-separated company slugs")
    parser.add_argument("--keep-existing", action="store_true")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    companies = json.loads((ROOT / "_data" / "companies.json").read_text(encoding="utf-8"))
    names = {company["slug"]: company["name"] for company in companies}
    only = {s.strip() for s in args.only.split(",")} if args.only else None
    results = []
    for slug, domain in COMPANY_DOMAINS.items():
        if only and slug not in only:
            continue
        if slug not in names:
            continue
        if args.keep_existing and any(LOGO_DIR.glob(slug + ".*")):
            results.append({"slug": slug, "name": names[slug], "domain": domain, "status": "kept"})
            continue
        if args.limit and len([r for r in results if r.get("status") == "downloaded"]) >= args.limit:
            break
        try:
            result = choose_logo(slug, names[slug], domain)
            print(f"ok {slug}: {result['source_url']}")
            results.append(result)
        except Exception as error:  # noqa: BLE001
            print(f"miss {slug}: {error}", file=sys.stderr)
            results.append({"slug": slug, "name": names[slug], "domain": domain, "status": "missing", "error": str(error)})
    MANIFEST_PATH.write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
    downloaded = sum(1 for r in results if r.get("status") == "downloaded")
    missing = sum(1 for r in results if r.get("status") == "missing")
    kept = sum(1 for r in results if r.get("status") == "kept")
    print(f"downloaded={downloaded} kept={kept} missing={missing}")
    return 0 if downloaded or kept else 1


if __name__ == "__main__":
    raise SystemExit(main())
