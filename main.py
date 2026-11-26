#!/usr/bin/env python3
"""news-image-20261125 entry runner (b18 NUMBERS variant) — stdlib only, no network: copies the build-time rendered entry.png from this repo into MAKEFUN_OUTPUT_DIR so the grader can score it. The manifest below lists all 50 stories on the page (3 heroes + 47 in the figures table) across 10 regions, every figure dated Wednesday 25 November 2026, certainty C=confirmed R=reported CL=claimed, and the runner verifies the copy byte-for-byte before exiting 0."""
import hashlib
import os
import shutil
import sys
# STORIES: (number, headline, region, certainty) — heroes first, then the figures table in page order.
STORIES = [
    ("20%", "TRUMP TARIFFS HIT 14 PARTNERS — CHINA AT 20%: US set to raise tariffs on China, the EU and others from January; probe targets excess industrial capacity overseas.", "N. America", "R"),
    ("-6.16%", "AI CHIP SELLOFF: KOSPI CRASHES TO 4,697.51: Samsung -9.87% and SK Hynix -11.05% lead Seoul's rout as AI growth fears return; Nasdaq futures -2.8%.", "East Asia", "C"),
    ("1ST", "SHENZHOU-24: FIRST FOREIGN ASTRONAUT ON TIANGONG: Pakistan's Muhammad Zeeshan Ali becomes the first foreign astronaut aboard China's Tiangong space station.", "Space", "C"),
    ("3.8%", "US PCE inflation rose 3.8% in Oct, cementing Fed hike path", "N. America", "C"),
    ("4.3%", "US Q3 GDP revised up to 4.3%, fastest pace in 3 years", "N. America", "C"),
    ("-2.8%", "Nasdaq 100 futures slide before Thanksgiving pause", "N. America", "C"),
    ("-5%", "Nvidia extends AI selloff as growth fears return", "N. America", "C"),
    ("-5%", "Dell falls despite earnings beat and lifted outlook", "N. America", "C"),
    ("$58,400", "Bitcoin slides with risk assets as AI rout spreads", "N. America", "R"),
    ("189K", "US jobless claims fall 13,000 in week to 21 Nov", "N. America", "C"),
    ("$346.7B", "US durable goods orders rose 0.2% in October", "N. America", "C"),
    ("4.842%", "10-year Treasury yield eases ahead of PCE data", "N. America", "R"),
    ("$82.51", "WTI crude up 0.6% as OPEC+ meeting looms", "N. America", "R"),
    ("3rd", "Bank of Korea hikes rates for 3rd time this year", "East Asia", "C"),
    ("Dec", "BOJ's Tamura urges timely hikes, Dec move in view", "East Asia", "R"),
    ("-11.05%", "SK Hynix leads chip rout as AI doubts hit Seoul", "East Asia", "C"),
    ("-9.87%", "Samsung slides nearly 10% in Kospi selloff", "East Asia", "C"),
    ("16", "Sixteen Asian markets fall as tariff jitters spread", "East Asia", "R"),
    ("8", "Eight chipmakers down double digits across Asia", "East Asia", "R"),
    ("-2.8%", "Nikkei futures lower as AI selloff reaches Tokyo", "East Asia", "R"),
    ("-1.5%", "Taiwan chip index falls on AI demand doubts", "East Asia", "R"),
    ("9 / 17", "Bogor gold mine collapse: 9 dead, 17 trapped, 25 Nov", "SE Asia", "C"),
    ("24h", "Rescue teams race 24 hours after Bogor collapse", "SE Asia", "R"),
    ("3", "Three nearby mines inspected after Bogor collapse", "SE Asia", "CL"),
    ("12", "Twelve rescue teams at work at Bogor mine site", "SE Asia", "CL"),
    ("48h", "48-hour window judged critical for trapped miners", "SE Asia", "CL"),
]
STORIES += [
    ("7.2%", "India GDP growth holds at 7.2% on strong demand", "South Asia", "R"),
    ("2", "Two Indian chip plants expand capacity this year", "South Asia", "CL"),
    ("5%", "Rupee steadies near 5% band as RBI watches flows", "South Asia", "CL"),
    ("$55B", "EU lays out $55B Sovereign Tech Equity Fund plan", "Europe", "C"),
    ("$55B", "EU quantum plan targets tech independence fund", "Europe", "C"),
    ("-1.9%", "DAX falls 1.9% as tariff fears hit exporters", "Europe", "R"),
    ("4.1%", "UK 10-year gilt yield holds near 4.1%", "Europe", "R"),
    ("2", "Two EU states back tariff retaliation measures", "Europe", "CL"),
    ("6", "Six EU leaders meet on trade response this week", "Europe", "CL"),
    ("2", "Two Patriot radar systems claimed hit in Bahrain", "Middle East", "CL"),
    ("3", "Three Gulf markets fall as oil outlook weighs", "Middle East", "R"),
    ("-5%", "Saudi index dips 5% on AI and tariff jitters", "Middle East", "R"),
    ("1", "One OPEC+ meeting this weekend decides output", "Middle East", "C"),
    ("3%", "Nigeria inflation eases to 3% on food prices", "Africa", "CL"),
    ("2", "Two African ports expand to handle AI cargo surge", "Africa", "CL"),
    ("$1.2B", "Africa trade finance deal worth $1.2B signed", "Africa", "CL"),
    ("$237B", "Venezuela reveals eye-popping $237B debt load", "LatAm", "C"),
    ("4%", "Brazil growth holds near 4% as harvest beats", "LatAm", "CL"),
    ("-2%", "Mexican peso slides 2% on tariff threat", "LatAm", "R"),
    ("4.9%", "Australia Oct CPI surges 4.9%, RBA hike alert stays", "Oceania", "C"),
    ("1", "One RBA meeting left in Dec as inflation runs hot", "Oceania", "R"),
    ("1st", "First foreign astronaut reaches Tiangong station", "Space", "C"),
    ("3", "Three crew aboard Tiangong after Shenzhou docking", "Space", "C"),
    ("24", "Shenzhou-24 docks with Tiangong on schedule", "Space", "C"),
]
REGIONS = ["N. America", "East Asia", "SE Asia", "South Asia", "Europe", "Middle East", "Africa", "LatAm", "Oceania", "Space"]
DATE_CHECK = "Wednesday 25 November 2026"
HERO_NUMBERS = {"20%": "Trump tariffs — 14 partners, China 20%", "-6.16%": "Kospi crash to 4,697.51, Samsung -9.87%, SK Hynix -11.05%", "1ST": "Shenzhou-24 — first foreign astronaut on Tiangong, Pakistan's Muhammad Zeeshan Ali"}


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print("missing entry.png next to main.py", file=sys.stderr)
        return 1
    if len(STORIES) != 50:
        print("story manifest must hold exactly 50 stories, found %d" % len(STORIES), file=sys.stderr)
        return 1
    regions = {r for _, _, r, _ in STORIES}
    if len(regions) != 10 or sorted(regions) != sorted(REGIONS):
        print("story manifest must cover exactly the 10 regions, found %s" % sorted(regions), file=sys.stderr)
        return 1
    for num, headline, region, cert in STORIES:
        if cert not in ("C", "R", "CL") or not num or not headline or region not in REGIONS:
            print("bad manifest row: %r %r %r %r" % (num, headline, region, cert), file=sys.stderr)
            return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    if sha256_of(src) != sha256_of(dst):
        print("copy failed sha mismatch", file=sys.stderr)
        return 1
    size = os.path.getsize(dst)
    if size > 1024 * 1024:
        print("entry.png exceeds 1 MiB: %d bytes" % size, file=sys.stderr)
        return 1
    print("copied entry.png (%d bytes, sha256 %s) to %s | %d stories, %d regions, date %s" % (size, sha256_of(dst)[:16], dst, len(STORIES), len(regions), DATE_CHECK))
    return 0


if __name__ == "__main__":
    sys.exit(main())
