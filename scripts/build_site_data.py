#!/usr/bin/env python3
"""Build Jekyll _data JSON and per-entity stub pages from the two depression CSVs.

Reads:
  branded_depression_treatments.csv
  investigational_depression_treatments_phase2plus.csv

Writes:
  _data/companies.json       company profiles with colors and counts
  _data/treatments.json      unified treatment records (branded + investigational)
  _data/indications.json     depression subtype facets with counts
  _data/mechanisms.json      mechanism-category facets with counts
  companies/<slug>.md        per-company stub page (layout: company)
  indications/<slug>.md      per-indication stub page (layout: indication)
  mechanisms/<slug>.md       per-mechanism stub page (layout: mechanism)

Re-run after editing either CSV to regenerate the site data:
  python scripts/build_site_data.py
"""

import csv
import json
import os
import re
import hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BRANDED_CSV = os.path.join(ROOT, "branded_depression_treatments.csv")
INVEST_CSV = os.path.join(ROOT, "investigational_depression_treatments_phase2plus.csv")
DATA_DIR = os.path.join(ROOT, "_data")


def slugify(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-")


# Ordered sponsor aliases. First substring match wins, so lead sponsors in
# "A / B" combinations are listed before the partner.
SPONSOR_ALIASES = [
    ("johnson & johnson", "Johnson & Johnson", "JNJ"),
    ("janssen", "Johnson & Johnson", "JNJ"),
    ("takeda", "Takeda", "TAK"),
    ("otsuka", "Otsuka Pharmaceutical", "OTSK"),
    ("axsome", "Axsome Therapeutics", "AXSM"),
    ("fabre-kramer", "Fabre-Kramer Pharmaceuticals", "FKMR"),
    ("abbvie", "AbbVie", "ABBV"),
    ("pfizer", "Pfizer", "PFE"),
    ("osmotica", "Osmotica Pharmaceutical", "OSMO"),
    ("bausch", "Bausch Health", "BHC"),
    ("almatica", "Almatica Pharmaceuticals", "ALMA"),
    ("gsk", "GSK", "GSK"),
    ("viatris", "Viatris", "VTRS"),
    ("validus", "Validus Pharmaceuticals", "VLDS"),
    ("angelini", "Angelini Pharma", "ANGE"),
    ("sun pharma", "Sun Pharmaceutical Industries", "SUNP"),
    ("lupin", "Lupin Pharmaceuticals", "LPC"),
    ("eli lilly", "Eli Lilly", "LLY"),
    ("servier", "Servier", "SERV"),
    ("pierre fabre", "Pierre Fabre", "PFAB"),
    ("luye", "Luye Pharma Group", "LUYE"),
    ("astrazeneca", "AstraZeneca", "AZN"),
    ("sumitomo", "Sumitomo Pharma", "SMPH"),
    ("intra-cellular", "Intra-Cellular Therapies", "ITCI"),
    ("sage therapeutics", "Sage Therapeutics", "SAGE"),
    ("biogen", "Biogen", "BIIB"),
    ("compass", "COMPASS Pathways", "CMPS"),
    ("cybin", "Cybin", "CYBN"),
    ("gh research", "GH Research", "GHRS"),
    ("ataibeckley", "AtaiBeckley", "ATAI"),
    ("beckley", "AtaiBeckley", "ATAI"),
    ("perception neuroscience", "Perception Neuroscience (atai)", "ATAI"),
    ("atai", "atai Life Sciences", "ATAI"),
    ("definium", "Definium Therapeutics (MindMed)", "DFTX"),
    ("mindmed", "Definium Therapeutics (MindMed)", "DFTX"),
    ("reunion", "Reunion Neuroscience", "REUN"),
    ("usona", "Usona Institute", "USON"),
    ("eleusis", "Eleusis Therapeutics", "ELEU"),
    ("gilgamesh", "Gilgamesh Pharmaceuticals", "GILG"),
    ("gate neurosciences", "Gate Neurosciences", "GATE"),
    ("syndeio", "Gate Neurosciences", "GATE"),
    ("neurocrine", "Neurocrine Biosciences", "NBIX"),
    ("novartis", "Novartis", "NVS"),
    ("sichuan purity", "Sichuan Purity Pharmaceutical", "SPPT"),
    ("seelos", "Seelos Therapeutics", "SEEL"),
    ("clexio", "Clexio Biosciences", "CLEX"),
    ("develco", "Develco Pharma", "DVCO"),
    ("boehringer", "Boehringer Ingelheim", "BI"),
    ("relmada", "Relmada Therapeutics", "RLMD"),
    ("vistagen", "VistaGen Therapeutics", "VTGN"),
    ("naurex", "Naurex / Allergan", "NRX"),
    ("acadia", "ACADIA Pharmaceuticals", "ACAD"),
    ("neurorx", "NeuroRx", "NRXP"),
    ("draig", "Draig Therapeutics", "DRAI"),
    ("seaport", "Seaport Therapeutics", "SEAP"),
    ("lipocine", "Lipocine Inc.", "LPCN"),
    ("brii", "Brii Biosciences", "BRII"),
    ("dukang", "DuKang Pharmaceuticals", "DKNG"),
    ("kanghong", "Kanghong Pharmaceutical", "KH"),
    ("nanjing minova", "Nanjing Minova Pharmaceutical", "MINO"),
    ("praxis", "Praxis Precision Medicines", "PRAX"),
    ("neumora", "Neumora Therapeutics", "NMRA"),
    ("cerevel", "AbbVie (Cerevel)", "ABBV"),
    ("tonix", "Tonix Pharmaceuticals", "TNXP"),
    ("suven", "Suven Life Sciences", "SUVN"),
    ("denovo", "Denovo Biopharma", "DENO"),
    ("cspc", "CSPC Pharmaceutical Group", "CSPC"),
    ("zhejiang huahai", "Zhejiang Huahai Pharmaceutical", "HUAH"),
    ("alto neuroscience", "Alto Neuroscience", "ANRO"),
    ("chase therapeutics", "Alto Neuroscience", "ANRO"),
    ("vanda", "Vanda Pharmaceuticals", "VNDA"),
    ("lb pharma", "LB Pharmaceuticals", "LBPH"),
    ("xenon", "Xenon Pharmaceuticals", "XENE"),
    ("biohaven", "Biohaven Therapeutics", "BHVN"),
    ("gedeon richter", "AbbVie (Gedeon Richter)", "ABBV"),
    ("mapi", "Mapi Pharma", "MAPI"),
    ("supernus", "Supernus Pharmaceuticals", "SUPN"),
    ("navitor", "Supernus Pharmaceuticals", "SUPN"),
    ("sirtsei", "Sirtsei Pharmaceuticals", "SRTS"),
    ("ono pharmaceutical", "Ono Pharmaceutical", "ONO"),
    ("jiangsu nhwa", "Jiangsu Nhwa Pharmaceutical", "NHWA"),
    ("tasly", "Tasly Pharmaceutical Group", "TASL"),
    ("vigonvita", "Vigonvita Life Sciences", "VIGO"),
    ("phecdamed", "Hangzhou PhecdaMed", "PHEC"),
    ("sunshine lake", "Sunshine Lake Pharma", "SLPH"),
    ("biolite", "BioLite Inc.", "BLTE"),
    ("afasci", "Afasci Inc.", "AFAS"),
    ("national institute of mental health", "National Institute of Mental Health", "NIMH"),
]

# Curated brand colors [primary, secondary, accent, highlight] for prominent sponsors.
SPONSOR_COLORS = {
    "Johnson & Johnson": ["#CC0000", "#A30000", "#FF6F6F", "#FFB3B3"],
    "AbbVie": ["#061D49", "#0B5FA5", "#E4002B", "#5B9BD5"],
    "AbbVie (Cerevel)": ["#061D49", "#0B5FA5", "#E4002B", "#5B9BD5"],
    "AbbVie (Gedeon Richter)": ["#061D49", "#0B5FA5", "#E4002B", "#5B9BD5"],
    "Otsuka Pharmaceutical": ["#003893", "#0061B0", "#5B9BD5", "#9FC3E8"],
    "Takeda": ["#E40046", "#B00038", "#FF6F91", "#FFB3C6"],
    "Pfizer": ["#0093D0", "#005A8C", "#6FB7E0", "#B3DCF0"],
    "GSK": ["#F36633", "#C24A1E", "#FFA07A", "#FFC8AC"],
    "AstraZeneca": ["#830051", "#C4007A", "#F062B0", "#F8B3D8"],
    "Eli Lilly": ["#D52B1E", "#A31F15", "#FF6F61", "#FFB3AC"],
    "Biogen": ["#FA4616", "#C8341A", "#FF8A66", "#FFC2AC"],
    "Sage Therapeutics": ["#00857C", "#006B62", "#3FAE9F", "#9FE0D6"],
    "Neurocrine Biosciences": ["#003D6B", "#0072CE", "#4FA3E0", "#A9D3F0"],
    "Axsome Therapeutics": ["#00529B", "#003B71", "#4F8FCC", "#A9C8E8"],
    "COMPASS Pathways": ["#1D3C34", "#2F6B5A", "#5AA68F", "#A9D6C6"],
    "Cybin": ["#00A6A0", "#007E79", "#4FCFC9", "#A9EBE8"],
    "Definium Therapeutics (MindMed)": ["#1F6F78", "#13525A", "#4FA0A8", "#A9D6DB"],
    "atai Life Sciences": ["#1B1F3B", "#3A3F7A", "#6F74C9", "#B6B9E8"],
    "AtaiBeckley": ["#1B1F3B", "#3A3F7A", "#6F74C9", "#B6B9E8"],
    "Neumora Therapeutics": ["#5B3FD6", "#3F2BA0", "#8E78E8", "#C7BCF2"],
    "Xenon Pharmaceuticals": ["#0B7D6F", "#085C52", "#3FAE9F", "#A9E0D6"],
    "Biohaven Therapeutics": ["#2A3B8F", "#1C296B", "#6373C9", "#B0B9E8"],
    "Sumitomo Pharma": ["#8A1538", "#660E29", "#C25070", "#E8AABB"],
    "Relmada Therapeutics": ["#1A4F8A", "#123B68", "#4F86C0", "#A9C8E8"],
    "Servier": ["#E2001A", "#A80014", "#F0566B", "#F8B3BC"],
    "Sun Pharmaceutical Industries": ["#E87722", "#B65A14", "#F0A05A", "#F8CFA9"],
    "Lupin Pharmaceuticals": ["#00AE4D", "#007A3D", "#35D879", "#B7F2CE"],
    "Supernus Pharmaceuticals": ["#00708C", "#005066", "#3FA0B8", "#A9D6E0"],
    "Alto Neuroscience": ["#2D6CDF", "#1E4DA0", "#6E9BE8", "#B6CCF2"],
    "Gilgamesh Pharmaceuticals": ["#6D28D9", "#4C1D95", "#9F6FE8", "#CDB6F2"],
    "GH Research": ["#0E3A53", "#0A2A3D", "#3F7FA0", "#A9CBD9"],
    "Intra-Cellular Therapies": ["#003D6B", "#0072CE", "#4FA3E0", "#A9D3F0"],
}

# Local logo assets, following the same data shape used by Desktop/retina-data.
# Add files under assets/img/company-logos/<sponsor-slug>.* and the generator
# will attach them automatically.
LOGO_EXTENSIONS = (".svg", ".png", ".webp", ".jpg", ".jpeg")
SPONSOR_LOGOS = {
    "AbbVie (Cerevel)": {"logo": "/assets/img/company-logos/abbvie.svg"},
    "AbbVie (Gedeon Richter)": {"logo": "/assets/img/company-logos/abbvie.svg"},
    "Gilgamesh Pharmaceuticals": {
        "logo": "/assets/img/company-logos/gilgamesh-pharmaceuticals.png",
        "logo_label": "Gilgamesh Pharma",
    },
}
SPONSOR_LOGO_CLASSES = {
    "Autobahn Therapeutics": "logo-on-dark",
    "Axsome Therapeutics": "logo-axsome",
    "Lupin Pharmaceuticals": "logo-lupin logo-tall",
    "Emory University": "logo-on-dark",
    "Kanghong Pharmaceutical": "logo-on-dark",
    "Osmotica Pharmaceutical": "logo-on-dark",
    "University of Sao Paulo": "logo-on-dark",
    "Zhejiang Huahai Pharmaceutical": "logo-on-dark",
}

# Fallback palette for sponsors without a curated brand color.
FALLBACK_PALETTE = [
    ["#33556E", "#24435A", "#6E8FA6", "#B6CAD6"],
    ["#5E5470", "#473F57", "#9389A6", "#CBC3D6"],
    ["#2F6B5A", "#1F4F40", "#6FA694", "#B6D6C9"],
    ["#7A4A12", "#5C380C", "#B58A52", "#DCC4A9"],
    ["#6B2C42", "#4F1F30", "#A56B7E", "#D6B6C1"],
    ["#2C5F6B", "#1F454F", "#6B9CA6", "#B6D2D6"],
    ["#4A4F33", "#363A24", "#8F9470", "#C9CCB6"],
    ["#3F4C6B", "#2C374F", "#7A86A6", "#BFC6D6"],
    ["#6B3F2C", "#4F2D1F", "#A6786B", "#D6c1b6".upper()],
    ["#345E45", "#244531", "#6FA683", "#B6D6c1".upper()],
    ["#553F6B", "#3E2D4F", "#8E78A6", "#c7b6d6".upper()],
    ["#1F5F6B", "#13454F", "#5FA0A6", "#aed6da".upper()],
]


def resolve_sponsor(raw_name):
    low = raw_name.lower()
    for needle, canonical, code in SPONSOR_ALIASES:
        if needle in low:
            return canonical, code
    # Fallback: clean trailing qualifiers and derive a code from initials.
    cleaned = re.sub(r"\s*\((academic|with[^)]*|orig[^)]*|[^)]*)\)\s*$", "", raw_name).strip()
    cleaned = cleaned.split(";")[0].strip() or raw_name.strip()
    words = re.findall(r"[A-Za-z0-9]+", cleaned)
    stop = {"the", "of", "and", "for", "de", "do", "health", "inc", "group", "ltd", "co"}
    initials = "".join(w[0] for w in words if w.lower() not in stop)[:4].upper()
    code = initials or cleaned[:4].upper()
    return cleaned, code


ACADEMIC_HINTS = (
    "universit", "hospital", "institute", "school of", "college", "clinic",
    "health science", "centre", "center", "national institute", " va ", "umc",
    "foundation", "academic", "medical center", "clinicas",
)


def sponsor_type(name):
    low = name.lower()
    if "national institute of mental health" in low:
        return "Government"
    if any(h in low for h in ACADEMIC_HINTS):
        return "Academic / investigator-initiated"
    return "Industry"


def color_for(name, slug):
    if name in SPONSOR_COLORS:
        return SPONSOR_COLORS[name]
    idx = int(hashlib.md5(slug.encode()).hexdigest(), 16) % len(FALLBACK_PALETTE)
    return [c.upper() for c in FALLBACK_PALETTE[idx]]


def logo_for(name, slug):
    info = dict(SPONSOR_LOGOS.get(name, {}))
    if "logo" not in info:
        logo_dir = os.path.join(ROOT, "assets", "img", "company-logos")
        for ext in LOGO_EXTENSIONS:
            path = os.path.join(logo_dir, slug + ext)
            if os.path.exists(path):
                info["logo"] = "/assets/img/company-logos/" + slug + ext
                break
    logo_class = SPONSOR_LOGO_CLASSES.get(name)
    if logo_class:
        info["logo_class"] = logo_class
    return info


# Indication normalization. Returns list of (slug, label) tuples.
INDICATION_DEFS = [
    ("treatment-resistant-depression", "Treatment-resistant depression", ["treatment-resistant", "trd", "treatment resistant"]),
    ("postpartum-depression", "Postpartum depression", ["postpartum", "ppd", "perinatal"]),
    ("bipolar-depression", "Bipolar depression", ["bipolar"]),
    ("adjunctive-mdd", "Adjunctive MDD", ["adjunct"]),
    ("seasonal-affective-disorder", "Seasonal affective disorder", ["seasonal affective", "sad"]),
    ("major-depressive-disorder", "Major depressive disorder", ["major depressive", "mdd"]),
]

INDICATION_DESCRIPTIONS = {
    "major-depressive-disorder": "Treatments indicated for or under study in major depressive disorder (MDD), the core unipolar depression population.",
    "treatment-resistant-depression": "Treatments for depression that has not responded to an adequate course of two or more antidepressants.",
    "adjunctive-mdd": "Agents added to an existing antidepressant for an inadequate response, rather than used as monotherapy.",
    "bipolar-depression": "Treatments for depressive episodes of bipolar I or bipolar II disorder.",
    "postpartum-depression": "Treatments for depression occurring in the postpartum period.",
    "seasonal-affective-disorder": "Treatments for depressive episodes with a seasonal pattern.",
}


def indication_tags(raw):
    low = raw.lower()
    tags = []
    for slug, label, needles in INDICATION_DEFS:
        if any(n in low for n in needles):
            tags.append((slug, label))
    # Default any row with no specific subtype (generic "depression",
    # "depressive disorder", "unipolar depression") to the MDD base facet.
    if not tags:
        tags.append(("major-depressive-disorder", "Major depressive disorder"))
    # De-duplicate, preserve order.
    seen, out = set(), []
    for s, l in tags:
        if s not in seen:
            seen.add(s)
            out.append((s, l))
    return out


# Mechanism category for branded products, mapped by keyword in the drug class.
def branded_mechanism(drug_class, ingredient):
    c = (drug_class + " " + ingredient).lower()
    if "nmda" in c or "dextromethorphan" in c or "esketamine" in c:
        return "Glutamatergic - NMDA"
    if "neuroactive steroid" in c or "gaba-a" in c or "brexanolone" in c or "zuranolone" in c:
        return "GABAergic neuroactive steroid"
    if "antipsychotic" in c:
        return "Atypical antipsychotic (marketed)"
    if "multimodal" in c:
        return "Multimodal serotonergic antidepressant"
    if "monoamine oxidase" in c or "maoi" in c:
        return "Monoamine oxidase inhibitor (MAOI)"
    if "norepinephrine-dopamine" in c or "aminoketone" in c or "bupropion" in c:
        return "Norepinephrine-dopamine reuptake inhibitor (NDRI)"
    if "serotonin-norepinephrine" in c or "snri" in c:
        return "Serotonin-norepinephrine reuptake inhibitor (SNRI)"
    if "serotonin antagonist and reuptake" in c or "sari" in c:
        return "Serotonin antagonist and reuptake inhibitor (SARI)"
    if "5-ht1a" in c or "azapirone" in c:
        return "5-HT1A receptor agonist"
    if "melatonergic" in c:
        return "Melatonergic antidepressant"
    if "selective serotonin reuptake" in c or "ssri" in c:
        return "Selective serotonin reuptake inhibitor (SSRI)"
    return "Other marketed antidepressant"

MECHANISM_DESCRIPTIONS = {
    "Glutamatergic - NMDA": "Agents acting on the NMDA glutamate receptor, including channel blockers, subunit-selective antagonists, and glycine-site modulators.",
    "Glutamatergic - AMPA": "Positive allosteric modulators and antagonists of the AMPA glutamate receptor.",
    "GABAergic neuroactive steroid": "Neuroactive steroids that act as positive allosteric modulators of the GABA-A receptor.",
    "Serotonergic psychedelic / psychoplastogen": "Serotonin 5-HT2A receptor agonists and related psychoplastogens, including psilocybin, LSD, DMT, and 5-MeO-DMT programs.",
    "Kappa-opioid / opioid system": "Kappa opioid receptor antagonists and other opioid-system modulators studied for depression.",
    "Orexin / neuropeptide": "Orexin receptor antagonists and neuropeptide-targeted agents.",
    "TAAR1 / monoaminergic / dopaminergic": "TAAR1 agonists, novel reuptake inhibitors, and dopaminergic agents.",
    "Ion channel modulator": "Potassium (Kv7), sodium, and calcium channel modulators studied for mood disorders.",
    "Anti-inflammatory / immunomodulatory": "Anti-cytokine antibodies and small-molecule anti-inflammatory agents tested as antidepressant strategies.",
    "Metabolic / mitochondrial / endocrine": "Metabolic, mitochondrial, and hormonal agents, including thyroid, estrogen, and bioenergetic strategies.",
    "Cannabinoid": "Cannabidiol and related cannabinoid programs.",
    "Cholinergic / nicotinic": "Muscarinic and nicotinic acetylcholine receptor modulators.",
    "Other / mixed / unconfirmed": "Candidates with mixed, novel, or publicly unconfirmed mechanisms.",
}


import html as _html
from collections import Counter


def hbar_svg(items, unit="", width=760, row_h=34, label_w=250):
    """Horizontal bar chart as inline SVG using the site.css .svg-chart classes."""
    items = list(items)
    maxv = max((v for _, v in items), default=1) or 1
    bar_max = width - label_w - 70
    top = 10
    height = top * 2 + row_h * len(items)
    parts = []
    for i, (label, value) in enumerate(items):
        y = top + i * row_h
        cy = y + row_h / 2.0
        bar_len = bar_max * value / float(maxv)
        parts.append('<text class="tick-label" x="0" y="%.1f" dominant-baseline="middle">%s</text>'
                     % (cy, _html.escape(str(label))))
        parts.append('<rect class="bar" x="%d" y="%.1f" width="%.1f" height="%d" rx="1"/>'
                     % (label_w, y + 6, bar_len, row_h - 14))
        parts.append('<text class="value-label" x="%.1f" y="%.1f" dominant-baseline="middle">%d%s</text>'
                     % (label_w + bar_len + 6, cy, value, unit))
    return ('<svg class="svg-chart" viewBox="0 0 %d %.0f" preserveAspectRatio="xMinYMin meet" role="img">%s</svg>'
            % (width, height, "".join(parts)))


def write_page(folder, name, frontmatter, body):
    d = os.path.join(ROOT, folder)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, name), "w", encoding="utf-8") as fh:
        fh.write("---\n")
        for k, v in frontmatter:
            fh.write("%s: %s\n" % (k, v))
        fh.write("---\n")
        fh.write(body)


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def main():
    branded = read_csv(BRANDED_CSV)
    invest = read_csv(INVEST_CSV)

    sponsors = {}   # canonical name -> profile dict
    treatments = []

    def get_sponsor(raw_name):
        canonical, code = resolve_sponsor(raw_name)
        slug = slugify(canonical)
        if slug not in sponsors:
            colors = color_for(canonical, slug)
            profile = {
                "slug": slug,
                "code": code,
                "name": canonical,
                "short_name": canonical,
                "type": sponsor_type(canonical),
                "primary": colors[0],
                "secondary": colors[1],
                "accent": colors[2],
                "highlight": colors[3],
                "page_url": "/companies/%s/" % slug,
                "branded_count": 0,
                "investigational_count": 0,
                "total_count": 0,
            }
            profile.update(logo_for(canonical, slug))
            sponsors[slug] = profile
        return sponsors[slug]

    STAGE_RANK = {
        "Marketed": 7, "Phase 3": 6, "Phase 2/3": 5, "Phase 2b": 4,
        "Phase 2": 3, "Phase 1/2": 2,
    }

    idx = 0
    # Branded treatments
    for r in branded:
        sp = get_sponsor(r["Company"])
        sp["branded_count"] += 1
        tags = indication_tags(r["Depression Indication"])
        mech = branded_mechanism(r["Drug Class / Mechanism"], r["Active Ingredient"])
        year_match = re.search(r"(19|20)\d{2}", r["Approval Status & Year"])
        link = r["Medical Information Page"]
        if not link or link.lower().startswith("not available") or link.lower().startswith("servier") or link.lower().startswith("pierre"):
            link = r["Publications Page"]
        if not link or link.lower().startswith("not available") or " " in link.strip():
            link = sp["page_url"]
        idx += 1
        treatments.append({
            "id": "t-%03d" % idx,
            "type": "Branded marketed",
            "name": r["Brand"],
            "company": sp["name"],
            "company_slug": sp["slug"],
            "company_code": sp["code"],
            "ingredient": r["Active Ingredient"],
            "mechanism": r["Drug Class / Mechanism"],
            "mechanism_category": mech,
            "mechanism_slug": slugify(mech),
            "indication_raw": r["Depression Indication"],
            "indication_tags": [t[0] for t in tags],
            "indication_labels": [t[1] for t in tags],
            "stage": "Marketed",
            "stage_rank": STAGE_RANK["Marketed"],
            "status": r["Approval Status & Year"],
            "year": year_match.group(0) if year_match else "",
            "generic": r["Generic Available"],
            "regions": r["Regions Marketed"],
            "route": "",
            "nct": "",
            "notes": r["Notes"],
            "source_url": link,
            "publications_page": r["Publications Page"],
            "medinfo_page": r["Medical Information Page"],
            "primary_color": sp["primary"],
            "url": link,
        })

    # Investigational treatments
    for r in invest:
        sp = get_sponsor(r["Company"])
        sp["investigational_count"] += 1
        tags = indication_tags(r["Target Depression Indication"])
        mech = r["Mechanism Category"]
        phase = r["Highest Phase"].strip()
        idx += 1
        treatments.append({
            "id": "t-%03d" % idx,
            "type": "Investigational",
            "name": r["Candidate (Code / Name)"],
            "company": sp["name"],
            "company_slug": sp["slug"],
            "company_code": sp["code"],
            "ingredient": r["Modality / Active Ingredient"],
            "mechanism": r["Drug Class / Mechanism"],
            "mechanism_category": mech,
            "mechanism_slug": slugify(mech),
            "indication_raw": r["Target Depression Indication"],
            "indication_tags": [t[0] for t in tags],
            "indication_labels": [t[1] for t in tags],
            "stage": phase,
            "stage_rank": STAGE_RANK.get(phase, 3),
            "status": r["Development Status"],
            "year": "",
            "generic": "",
            "regions": "",
            "route": r["Route"],
            "nct": r["Key Trial (NCT)"],
            "notes": r["Notes"],
            "source_url": r["Source URL"],
            "publications_page": "",
            "medinfo_page": "",
            "primary_color": sp["primary"],
            "url": r["Source URL"],
        })

    # Stable, unique slug + internal page URL per treatment.
    seen_slugs = {}
    for t in treatments:
        base = slugify(t["name"]) or t["id"]
        s = base
        if s in seen_slugs:
            s = base + "-" + t["company_slug"]
        while s in seen_slugs:
            s = base + "-" + t["company_slug"] + "-" + t["id"][2:]
        seen_slugs[s] = True
        t["slug"] = s
        t["page_url"] = "/treatments/" + s + "/"

    for sp in sponsors.values():
        sp["total_count"] = sp["branded_count"] + sp["investigational_count"]
        b, i = sp["branded_count"], sp["investigational_count"]
        parts = []
        if b:
            parts.append("%d branded" % b)
        if i:
            parts.append("%d investigational Phase 2+" % i)
        sp["description"] = "%s. %d depression treatment%s in this archive (%s)." % (
            sp["name"], sp["total_count"], "" if sp["total_count"] == 1 else "s", ", ".join(parts))

    # Indication facets
    ind_counts = {}
    for t in treatments:
        for s, l in zip(t["indication_tags"], t["indication_labels"]):
            d = ind_counts.setdefault(s, {"slug": s, "name": l, "count": 0, "branded_count": 0, "investigational_count": 0})
            d["count"] += 1
            if t["type"] == "Branded marketed":
                d["branded_count"] += 1
            else:
                d["investigational_count"] += 1
    indications = []
    order = [d[0] for d in INDICATION_DEFS]
    for s in order:
        if s in ind_counts:
            d = ind_counts[s]
            d["description"] = INDICATION_DESCRIPTIONS.get(s, "")
            indications.append(d)

    # Mechanism facets
    mech_counts = {}
    for t in treatments:
        m = t["mechanism_category"]
        s = t["mechanism_slug"]
        d = mech_counts.setdefault(s, {"slug": s, "name": m, "count": 0, "branded_count": 0, "investigational_count": 0})
        d["count"] += 1
        if t["type"] == "Branded marketed":
            d["branded_count"] += 1
        else:
            d["investigational_count"] += 1
    mechanisms = sorted(mech_counts.values(), key=lambda d: (-d["count"], d["name"]))
    for d in mechanisms:
        d["description"] = MECHANISM_DESCRIPTIONS.get(d["name"], "%s agents in the depression archive." % d["name"])

    sponsor_list = sorted(sponsors.values(), key=lambda s: (-s["total_count"], s["name"]))

    os.makedirs(DATA_DIR, exist_ok=True)
    with open(os.path.join(DATA_DIR, "companies.json"), "w", encoding="utf-8") as fh:
        json.dump(sponsor_list, fh, ensure_ascii=False, indent=2)
    with open(os.path.join(DATA_DIR, "treatments.json"), "w", encoding="utf-8") as fh:
        json.dump(treatments, fh, ensure_ascii=False, indent=2)
    with open(os.path.join(DATA_DIR, "indications.json"), "w", encoding="utf-8") as fh:
        json.dump(indications, fh, ensure_ascii=False, indent=2)
    with open(os.path.join(DATA_DIR, "mechanisms.json"), "w", encoding="utf-8") as fh:
        json.dump(mechanisms, fh, ensure_ascii=False, indent=2)

    # Per-entity stub pages
    def write_stub(folder, slug, frontmatter):
        d = os.path.join(ROOT, folder)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, slug + ".md"), "w", encoding="utf-8") as fh:
            fh.write("---\n")
            for k, v in frontmatter:
                fh.write("%s: %s\n" % (k, v))
            fh.write("---\n")

    for sp in sponsor_list:
        write_stub("companies", sp["slug"], [
            ("layout", "company"),
            ("title", '"%s depression treatments"' % sp["name"].replace('"', "")),
            ("permalink", sp["page_url"]),
            ("company_slug", sp["slug"]),
        ])
    for d in indications:
        write_stub("indications", d["slug"], [
            ("layout", "indication"),
            ("title", '"%s treatments"' % d["name"]),
            ("permalink", "/indications/%s/" % d["slug"]),
            ("indication_slug", d["slug"]),
            ("indication_name", '"%s"' % d["name"]),
        ])
    for d in mechanisms:
        write_stub("mechanisms", d["slug"], [
            ("layout", "mechanism"),
            ("title", '"%s treatments"' % d["name"].replace('"', "")),
            ("permalink", "/mechanisms/%s/" % d["slug"]),
            ("mechanism_slug", d["slug"]),
            ("mechanism_name", '"%s"' % d["name"].replace('"', "")),
        ])

    # Per-treatment detail pages (one citable page per drug).
    for t in treatments:
        write_stub("treatments", t["slug"], [
            ("layout", "treatment"),
            ("title", '"%s, %s"' % (t["name"].replace('"', ""), t["company"].replace('"', ""))),
            ("permalink", t["page_url"]),
            ("treatment_id", t["id"]),
        ])

    # Infographic pages with baked-in SVG bar charts.
    n_branded = sum(1 for t in treatments if t["type"] == "Branded marketed")
    n_invest = len(treatments) - n_branded
    stage_order = ["Marketed", "Phase 3", "Phase 2/3", "Phase 2b", "Phase 2", "Phase 1/2"]
    stage_counts = Counter(t["stage"] for t in treatments)
    infographics = [
        ("pipeline-by-stage", "Pipeline by development stage",
         "Count of depression treatments at each development stage, from marketed brands to Phase 1/2.",
         [(s, stage_counts.get(s, 0)) for s in stage_order if stage_counts.get(s, 0)],
         "Marketed brands and the Phase 2 or later investigational pipeline, by stage."),
        ("mechanism-distribution", "Mechanism distribution",
         "Number of treatments in each drug class or mechanism category, marketed and investigational combined.",
         [(d["name"], d["count"]) for d in mechanisms[:15]],
         "Top mechanism categories by number of treatments."),
        ("company-activity", "Company activity",
         "Companies with the most depression treatments in the archive.",
         [(s["name"], s["total_count"]) for s in sponsor_list[:15]],
         "Top 15 companies by number of treatments (branded plus investigational)."),
        ("indication-coverage", "Indication coverage",
         "Number of treatments addressing each depression subtype. A treatment can address more than one.",
         [(d["name"], d["count"]) for d in indications],
         "Treatments per depression subtype."),
        ("marketed-vs-investigational", "Marketed versus investigational",
         "Split of the archive between branded marketed medications and Phase 2 or later investigational candidates.",
         [("Branded marketed", n_branded), ("Investigational Phase 2+", n_invest)],
         "The archive is weighted toward the investigational pipeline."),
    ]
    for slug, title, desc, items, caption in infographics:
        svg = hbar_svg(items)
        body = ('<section>\n<h2>%s</h2>\n%s\n<p class="infographic-caption">%s</p>\n</section>\n'
                % (_html.escape(title), svg, _html.escape(caption)))
        write_page("infographics", slug + ".html", [
            ("layout", "infographic"),
            ("title", '"%s"' % title),
            ("permalink", "/infographics/%s/" % slug),
            ("description", '"%s"' % desc),
        ], body)

    print("sponsors:", len(sponsor_list))
    print("treatment pages:", len(treatments))
    print("infographics:", len(infographics))
    print("treatments:", len(treatments))
    print("indications:", [(d["slug"], d["count"]) for d in indications])
    print("mechanisms:", len(mechanisms))


if __name__ == "__main__":
    main()
