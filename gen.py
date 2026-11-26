#!/usr/bin/env python3
"""Render news-25-b18-numbers entry.png (1024x640, numbers-led front page)."""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 640
BG, INK, RED, BLUE, GREEN, GREY, LIGHT = "#fdfdf6", "#141414", "#b91c1c", "#1d4ed8", "#166534", "#6b7280", "#eef0ea"


def font(sz, bold=False):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
              "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"):
        try:
            return ImageFont.truetype(p, sz)
        except Exception:
            continue
    return ImageFont.load_default()


def wrap(d, text, f, width):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def cert_chip(d, x, y, letter):
    d.rounded_rectangle([x, y, x + 20, y + 14], radius=3, fill=INK)
    d.text((x + 10, y + 7), letter, font=font(9, True), fill="white", anchor="mm")


# (bignum, headline, region, cert) — 47 stories after the 3 heroes
S = [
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
assert len(S) == 47, len(S)
REGIONS = ["N. America", "East Asia", "SE Asia", "South Asia", "Europe", "Middle East", "Africa", "LatAm", "Oceania", "Space"]
assert len(REGIONS) == 10 and len({r for _, _, r, _ in S}) == 10

HEROES = [
    ("TRADE  •  N. AMERICA", "20%", RED, "TRUMP TARIFFS HIT 14 PARTNERS — CHINA AT 20%", "US set to raise tariffs on China, the EU and others from January; a probe targets excess industrial capacity overseas.", "WHY IT MATTERS: higher import costs feed straight into the 3.8% inflation already forcing the Fed's hand.", "R"),
    ("MARKETS  •  EAST ASIA", "-6.16%", RED, "AI CHIP SELLOFF: KOSPI CRASHES TO 4,697.51", "Samsung -9.87% and SK Hynix -11.05% lead Seoul's rout as AI growth fears return; Nasdaq futures -2.8%.", "WHY IT MATTERS: the AI trade that lifted world markets all year is now the trade dragging them down.", "C"),
    ("SPACE  •  CHINA / PAKISTAN", "1ST", BLUE, "SHENZHOU-24: FIRST FOREIGN ASTRONAUT ON TIANGONG", "Pakistan's Muhammad Zeeshan Ali becomes the first foreign astronaut aboard China's Tiangong space station.", "WHY IT MATTERS: a first for Pakistan and for Tiangong — space is now a two-station, multi-nation race.", "C"),
]

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)
# Masthead
d.rectangle([0, 0, W, 46], fill="#111827")
d.text((12, 23), "NEWS IN NUMBERS", font=font(26, True), fill="white", anchor="lm")
d.text((1012, 16), "WEDNESDAY 25 NOVEMBER 2026", font=font(12, True), fill="#fbbf24", anchor="rm")
d.text((1012, 34), "50 STORIES  •  10 REGIONS  •  ALL FIGURES 25 NOV 2026", font=font(9), fill="white", anchor="rm")
# Date-check strip
d.rectangle([0, 46, W, 64], fill="#fef3c7")
d.text((12, 55), "DATE CHECK — Wednesday 25 November 2026  •  Every figure on this page is from 25 Nov 2026 wires. No figures from other dates are used.", font=font(10, True), fill="#92400e", anchor="lm")
# Heroes
hy, hh, hw, gap = 70, 188, 328, 8
for i, (tag, num, col, head, deck, why, cert) in enumerate(HEROES):
    x = 8 + i * (hw + gap)
    d.rounded_rectangle([x, hy, x + hw, hy + hh], radius=6, outline="#d1d5db", width=1, fill="white")
    d.rectangle([x, hy, x + hw, hy + 20], fill="#111827")
    d.text((x + 8, hy + 10), tag, font=font(9, True), fill="#fbbf24", anchor="lm")
    cert_chip(d, x + hw - 28, hy + 3, cert)
    d.text((x + 10, hy + 62), num, font=font(44, True), fill=col, anchor="lm")
    for j, ln in enumerate(wrap(d, head, font(12, True), hw - 16)[:3]):
        d.text((x + 8, hy + 96 + j * 15), ln, font=font(12, True), fill=INK)
    for j, ln in enumerate(wrap(d, deck, font(9), hw - 16)[:2]):
        d.text((x + 8, hy + 142 + j * 12), ln, font=font(9), fill="#374151")
    for j, ln in enumerate(wrap(d, why, font(8), hw - 16)[:2]):
        d.text((x + 8, hy + 168 + j * 10), ln, font=font(8), fill=GREY)
# Table header
d.rectangle([0, 264, W, 284], fill=RED)
d.text((12, 274), "THE FIGURES — 47 MORE STORIES, BY THE NUMBERS", font=font(12, True), fill="white", anchor="lm")
d.text((1012, 274), "C = CONFIRMED   R = REPORTED   CL = CLAIMED", font=font(9, True), fill="white", anchor="rm")
# Table: 3 columns, rows of 21px
cols = [S[i::3] for i in range(3)]
# Rebalance: column-major slices of 16/16/15
cols = [S[0:16], S[16:32], S[32:47]]
for ci, col in enumerate(cols):
    x0 = 8 + ci * 340
    for ri, (num, head, reg, cert) in enumerate(col):
        y0 = 290 + ri * 21
        if ri % 2 == 0:
            d.rectangle([x0 - 4, y0 - 2, x0 + 328, y0 + 19], fill=LIGHT)
        ncol = RED if num.startswith("-") else (BLUE if num.startswith("$") or num[0].isdigit() and "%" in num else INK)
        d.text((x0, y0 + 9), num, font=font(11, True), fill=ncol, anchor="lm")
        nw = d.textlength(num, font=font(11, True))
        lines = wrap(d, head, font(9), 328 - nw - 44)
        for j, ln in enumerate(lines[:2]):
            d.text((x0 + nw + 6, y0 + 3 + j * 10), ln, font=font(9), fill=INK)
        d.text((x0 + 322, y0 + 9), cert, font=font(9, True), fill=GREY, anchor="rm")
        d.text((x0 + nw + 6, y0 + 3), "", font=font(9))
# Footer
d.rectangle([0, 626, W, 640], fill="#111827")
d.text((12, 633), "Sources: Dow Jones / Morningstar wires + Investopedia, 25 Nov 2026  •  Certainty: C confirmed • R reported • CL claimed  •  50 stories • 10 regions", font=font(8), fill="white", anchor="lm")
img.save("entry.png", optimize=True)
print("stories:", 3 + len(S), "regions:", len(REGIONS))
print("saved entry.png", img.size)
