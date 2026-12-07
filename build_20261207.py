"""Illustrated card front page for a single day of world news.

Thirteen tiles in a 3/5/5 grid over a stat strip, a UTC rail, a pin map and an
"also on the day" tail. Every tile carries its own drawn scene; places, dates
and source counts live in the data block so an edition is a data swap.

Run: python3 build_20261207.py   ->  render7.html
"""
import pathlib

REPO = pathlib.Path(__file__).parent
OUT = REPO / "render7.html"
MAP_PATHS = pathlib.Path("/home/ariali/.hermes/cache/scratch/land_paths.txt")

# ---------------------------------------------------------------- scene bank
# Full-width strips, viewBox 0 0 360 76. "$" is the white token, replaced at
# load time; the page accent is used only as a knockout inside white shapes.
SC = {
    # flooded camps: waterline, tents, rain
    "flood": '<g opacity=".28"><path d="M0 44V24h14l6-8 6 8h10V16h8l5-7 5 7h11V28h16l6-6 6 6h12V20h9l5-7 5 7h9v24Z" fill="$"/></g>'
             '<rect y="46" width="360" height="30" fill="$" opacity=".2"/>'
             '<path d="M0 50q22-6 44 0t44 0 44 0 44 0 44 0 44 0 44 0 44 0" stroke="$" stroke-width="2.5" fill="none" opacity=".9"/>'
             '<path d="M18 66q26-5 52 0t52 0 52 0 52 0" stroke="$" stroke-width="1.6" fill="none" opacity=".45"/>'
             '<path d="M30 52 62 22 94 52Z" fill="$"/><path d="M38 52V44h10v8Z" style="fill:var(--accent)"/>'
             '<path d="M104 52 132 26 160 52Z" fill="$"/><path d="M112 52V45h9v7Z" style="fill:var(--accent)"/>'
             '<path d="M28 26v-3M46 34v-3M64 22v-3M82 38v-3M100 28v-3M118 34v-3M136 24v-3" stroke="$" stroke-width="2" opacity=".55"/>',
    # village under attack: huts, smoke
    "attack": '<g opacity=".26"><circle cx="250" cy="22" r="13" fill="$"/><circle cx="266" cy="12" r="9" fill="$"/><circle cx="236" cy="30" r="8" fill="$"/>'
              '<circle cx="120" cy="18" r="11" fill="$"/><circle cx="134" cy="8" r="7" fill="$"/></g>'
              '<rect y="58" width="360" height="18" fill="$" opacity=".22"/>'
              '<path d="M22 58 58 32 94 58Z" fill="$"/><rect x="36" y="58" width="46" height="10" fill="$"/>'
              '<path d="M104 58 138 34 172 58Z" fill="$"/><rect x="118" y="58" width="40" height="10" fill="$"/>'
              '<path d="M188 58 216 38 244 58Z" fill="$"/><rect x="200" y="58" width="32" height="10" fill="$"/>'
              '<path d="M262 58V42h30v16Z" fill="$"/><path d="M277 58V50h6v8Z" style="fill:var(--accent)"/>'
              '<path d="M300 58 322 44 344 58Z" fill="$"/>'
              '<path d="M320 34c-3 4-3 8 1 10" stroke="$" stroke-width="2" fill="none" opacity=".6"/>',
    # water cannon at sea: cutter bow, jet, small boat
    "ship": '<rect y="50" width="360" height="26" fill="$" opacity=".22"/>'
            '<path d="M0 52q24-5 48 0t48 0 48 0 48 0 48 0 48 0 48 0" stroke="$" stroke-width="2.2" fill="none" opacity=".85"/>'
            '<path d="M0 34h128l14 18H0Z" fill="$"/><rect x="26" y="16" width="54" height="18" fill="$"/>'
            '<path d="M34 20h10v8H34Z" style="fill:var(--accent)"/><path d="M50 20h10v8H50Z" style="fill:var(--accent)"/>'
            '<path d="M66 20h10v8H66Z" style="fill:var(--accent)"/>'
            '<path d="M86 16v-10M86 4l22 4-22 4" stroke="$" stroke-width="2" fill="none"/>'
            '<path d="M150 30c30 6 46 14 56 24" stroke="$" stroke-width="3" fill="none" opacity=".95"/>'
            '<path d="M150 38c24 6 38 12 46 20" stroke="$" stroke-width="2.4" fill="none" opacity=".7"/>'
            '<path d="M150 46c16 4 26 9 32 14" stroke="$" stroke-width="2" fill="none" opacity=".5"/>'
            '<path d="M232 52h64l8 8h-72Z" fill="$"/><rect x="250" y="44" width="16" height="9" fill="$"/>',
    # heat beside snow: split country
    "sun": '<path d="M300 0v76" stroke="$" stroke-width="1" opacity=".3"/>'
           '<circle cx="84" cy="34" r="20" fill="$"/>'
           '<path d="M84 4v10M84 54v10M50 34h10M108 34h10M60 10l7 7M101 51l7 7M108 10l-7 7M67 51l-7 7" stroke="$" stroke-width="2.6"/>'
           '<g stroke="$" stroke-width="2.2" fill="none" opacity=".9">'
           '<path d="M232 20v16M224 24l16 8M240 24l-16 8"/>'
           '<path d="M292 30v14M285 33l14 8M299 33l-14 8"/>'
           '<path d="M262 48v14M255 51l14 8M269 51l-14 8"/></g>'
           '<path d="M200 62V50h20v12ZM322 62V46h26v16Z" fill="$"/>'
           '<path d="M0 62h360" stroke="$" stroke-width="2" opacity=".4"/>',
    # burning tanker: hull, flame, smoke
    "tanker": '<rect y="50" width="360" height="26" fill="$" opacity=".2"/>'
              '<path d="M0 52q30-5 60 0t60 0 60 0 60 0 60 0 60 0" stroke="$" stroke-width="2.2" fill="none" opacity=".85"/>'
              '<path d="M10 34h244l24 18H10Z" fill="$"/><rect x="56" y="20" width="74" height="14" fill="$"/>'
              '<path d="M70 26h14v8H70Z" style="fill:var(--accent)"/><path d="M92 26h14v8H92Z" style="fill:var(--accent)"/>'
              '<circle cx="146" cy="46" r="8" style="fill:var(--accent)"/><circle cx="172" cy="46" r="8" style="fill:var(--accent)"/>'
              '<path d="M214 36c-16-9-19-27-11-46 12 8 18 26 11 46Z" fill="$"/>'
              '<path d="M214 34c-9-6-11-18-6-30 7 6 10 18 6 30Z" style="fill:var(--accent)"/>'
              '<path d="M244 36c-11-7-14-20-8-34 9 6 13 20 8 34Z" fill="$" opacity=".9"/>'
              '<path d="M186 36c-7-4-9-13-5-21 5 4 8 12 5 21Z" fill="$" opacity=".7"/>'
              '<path d="M206 8c-9-5-13-15-11-24M242 2c7-4 10-11 8-17M186 18c-7-4-10-11-8-17" stroke="$" stroke-width="4" fill="none" opacity=".26"/>'
              '<path d="M264 52h60l8 8h-68Z" fill="$" opacity=".8"/><rect x="278" y="44" width="16" height="8" fill="$" opacity=".8"/>',
    # search at sea: sonar arcs, aircraft
    "plane": '<path d="M0 52h360" stroke="$" stroke-width="2" opacity=".5"/>'
             '<path d="M0 60h360M0 68h360" stroke="$" stroke-width="1.2" opacity=".22"/>'
             '<path d="M120 52a34 34 0 0 1 68 0" stroke="$" stroke-width="2.2" fill="none" opacity=".85"/>'
             '<path d="M104 52a50 50 0 0 1 100 0" stroke="$" stroke-width="1.8" fill="none" opacity=".55"/>'
             '<path d="M88 52a66 66 0 0 1 132 0" stroke="$" stroke-width="1.4" fill="none" opacity=".35"/>'
             '<path d="M154 52v-8" stroke="$" stroke-width="2.4"/><circle cx="154" cy="52" r="4" fill="$"/>'
             '<path d="M236 22c14 0 22-3 30-3 6 0 6 4 0 5l-16 2 8 8-6 2-12-8-10 8-5-2 6-10-14 1-4-3 4-3 13 1Z" fill="$"/>'
             '<circle cx="252" cy="34" r="2.4" fill="$" opacity=".6"/><circle cx="262" cy="40" r="2.4" fill="$" opacity=".4"/>',
    # museum theft: empty frame, plinth, gallery rail
    "frame": '<rect y="54" width="360" height="22" fill="$" opacity=".18"/>'
             '<path d="M0 54h360" stroke="$" stroke-width="2" opacity=".5"/>'
             '<path d="M120 54 150 6M240 54 210 6" stroke="$" stroke-width="3" opacity=".5"/>'
             '<rect x="128" y="10" width="104" height="34" fill="none" stroke="$" stroke-width="6"/>'
             '<rect x="140" y="16" width="80" height="22" fill="$" opacity=".12"/>'
             '<path d="M172 4v-2M180 4c4 3 4 7 0 10s-4 7 0 10" stroke="$" stroke-width="2" fill="none" opacity=".55"/>'
             '<path d="M150 30l14-9 14 12 10-8 12 14" stroke="$" stroke-width="2.2" fill="none" opacity=".5"/>'
             '<path d="M30 54v-16M64 54v-16" stroke="$" stroke-width="2.6" opacity=".8"/>'
             '<path d="M30 38q17 9 34 0" stroke="$" stroke-width="1.8" fill="none" opacity=".6"/>'
             '<path d="M296 54v-16M330 54v-16" stroke="$" stroke-width="2.6" opacity=".8"/>'
             '<path d="M296 38q17 9 34 0" stroke="$" stroke-width="1.8" fill="none" opacity=".6"/>',
    # platform ban: handset, struck-through profiles
    "phone": '<rect x="40" y="6" width="46" height="64" rx="7" fill="$"/>'
             '<rect x="50" y="14" width="26" height="34" rx="3" style="fill:var(--accent)"/>'
             '<circle cx="63" cy="56" r="4" style="fill:var(--accent)"/>'
             '<g opacity=".9"><circle cx="132" cy="26" r="10" fill="$"/><circle cx="164" cy="26" r="10" fill="$"/><circle cx="196" cy="26" r="10" fill="$"/></g>'
             '<g opacity=".9"><path d="M124 18l16 16M140 18l-16 16M156 18l16 16M172 18l-16 16M188 18l16 16M204 18l-16 16" stroke="var(--accent)" stroke-width="3"/></g>'
             '<g opacity=".4"><circle cx="132" cy="56" r="8" fill="$"/><circle cx="160" cy="56" r="8" fill="$"/><circle cx="188" cy="56" r="8" fill="$"/><circle cx="216" cy="56" r="8" fill="$"/></g>'
             '<path d="M256 30l30 22-12 2 6 12-7 3-6-12-11 6Z" fill="$"/>',
    # basilica: colonnade, dome, crowd
    "cross": '<path d="M0 56h360" stroke="$" stroke-width="2" opacity=".45"/>'
             '<path d="M233 2h5v22h-5Z" fill="$"/><path d="M225 9h21v5h-21Z" fill="$"/>'
             '<path d="M206 36c0-16 12-26 27-26s27 10 27 26Z" fill="$"/><rect x="200" y="36" width="72" height="7" fill="$"/>'
             '<path d="M206 43h60v3h-60Z" fill="$" opacity=".7"/>'
             '<g opacity=".92"><path d="M14 56V32h9v24ZM40 56V32h9v24ZM66 56V32h9v24ZM92 56V32h9v24ZM118 56V32h9v24ZM144 56V32h9v24Z" fill="$"/>'
             '<path d="M14 32q7-11 15 0M40 32q7-11 15 0M66 32q7-11 15 0M92 32q7-11 15 0M118 32q7-11 15 0M144 32q7-11 15 0" stroke="$" stroke-width="2.4" fill="none"/>'
             '<path d="M8 58h152v3H8Z" fill="$" opacity=".8"/></g>'
             '<g opacity=".55"><circle cx="30" cy="64" r="4" fill="$"/><circle cx="48" cy="64" r="4" fill="$"/><circle cx="66" cy="64" r="4" fill="$"/><circle cx="84" cy="64" r="4" fill="$"/><circle cx="102" cy="64" r="4" fill="$"/><circle cx="120" cy="64" r="4" fill="$"/><circle cx="138" cy="64" r="4" fill="$"/></g>',
    # quake: broken blocks, crane, rescuer
    "rubble": '<rect y="58" width="360" height="18" fill="$" opacity=".2"/>'
              '<path d="M0 58V34h26V22h22v36ZM54 58V28h30v30ZM126 58V18h24v40Z" fill="$"/>'
              '<path d="M92 58V40h26v18Z" fill="$" opacity=".7"/>'
              '<path d="M96 44h8v8h-8ZM140 30h9v8h-9Z" style="fill:var(--accent)" opacity=".9"/>'
              '<path d="M196 58 214 34l20 24Z" fill="$"/><path d="M240 58 254 42l16 16Z" fill="$" opacity=".8"/>'
              '<path d="M286 58V30h10v28Z" fill="$"/><path d="M291 30V14M282 14h30" stroke="$" stroke-width="3"/>'
              '<path d="M316 14v10l24 6-24 6" stroke="$" stroke-width="2" fill="none"/>'
              '<circle cx="178" cy="48" r="5" fill="$" opacity=".9"/>'
              '<path d="M178 53v9M170 58h16" stroke="$" stroke-width="2.4"/>'
              '<g opacity=".22"><circle cx="70" cy="16" r="9" fill="$"/><circle cx="150" cy="10" r="7" fill="$"/></g>',
    # election: ballot box, queue, tally
    "ballot": '<rect y="58" width="360" height="18" fill="$" opacity=".2"/>'
              '<path d="M104 30h92v28h-92Z" fill="$"/><path d="M104 30h92v6h-92Z" style="fill:var(--accent)"/>'
              '<path d="M140 18h20v12h-20Z" fill="$" opacity=".85"/>'
              '<path d="M60 58V40h52v18Z" fill="$" opacity=".55"/>'
              '<path d="M64 40q22-9 44 0" stroke="$" stroke-width="2" fill="none" opacity=".8"/>'
              '<path d="M226 58V42h40v16Z" fill="$" opacity=".4"/>'
              '<path d="M246 42c-6-4-6-12 0-16M254 42c6-4 6-12 0-16" stroke="$" stroke-width="2" fill="none" opacity=".7"/>'
              '<path d="M292 58V34h10v24ZM312 58V26h10v32ZM332 58V40h10v18Z" fill="$" opacity=".85"/>',
    # market: stalls, awning, crowd
    "market": '<path d="M0 58h360" stroke="$" stroke-width="2" opacity=".45"/>'
              '<path d="M18 58V40h96v18Z" fill="$"/><path d="M10 40h112l-8-10H18Z" fill="$" opacity=".85"/>'
              '<path d="M34 48h10v10h-10ZM56 48h10v10h-10ZM78 48h10v10h-10Z" style="fill:var(--accent)" opacity=".85"/>'
              '<path d="M130 58V40h96v18Z" fill="$" opacity=".85"/><path d="M122 40h112l-8-10h-96Z" fill="$" opacity=".7"/>'
              '<path d="M242 58V38h74v20Z" fill="$" opacity=".7"/><path d="M234 38h90l-8-10h-74Z" fill="$" opacity=".55"/>'
              '<g opacity=".5"><circle cx="30" cy="66" r="4" fill="$"/><circle cx="52" cy="66" r="4" fill="$"/><circle cx="74" cy="66" r="4" fill="$"/>'
              '<circle cx="150" cy="66" r="4" fill="$"/><circle cx="172" cy="66" r="4" fill="$"/><circle cx="264" cy="66" r="4" fill="$"/></g>',
    # sanctions / industry: stacks, pipeline, gauge
    "plant": '<rect y="56" width="360" height="20" fill="$" opacity=".2"/>'
             '<path d="M22 56V22h18v34ZM48 56V34h14v22ZM70 56V14h20v42Z" fill="$"/>'
             '<path d="M96 56V30h26v26ZM130 56V40h22v16Z" fill="$" opacity=".8"/>'
             '<path d="M74 14v-8h12" stroke="$" stroke-width="3" fill="none"/>'
             '<g opacity=".3"><circle cx="86" cy="2" r="9" fill="$"/><circle cx="98" cy="-6" r="6" fill="$"/></g>'
             '<path d="M170 46h180" stroke="$" stroke-width="6" opacity=".8"/>'
             '<path d="M170 46h180" stroke="var(--accent)" stroke-width="2.4" opacity=".9"/>'
             '<circle cx="200" cy="46" r="8" fill="$"/><circle cx="290" cy="46" r="8" fill="$"/>'
             '<path d="M200 30v8M290 30v8" stroke="$" stroke-width="3"/>'
             '<circle cx="200" cy="24" r="6" style="fill:var(--accent)"/><circle cx="290" cy="24" r="6" fill="$"/>'
             '<path d="M262 56V30h8v26Z" fill="$" opacity=".6"/>',
}
S = {k: v.replace("$", "#FFFFFF") for k, v in SC.items()}

DATE_LINE = "MONDAY 7 DECEMBER 2026"
DISPATCH = "Dispatch 07"

# ---------------------------------------------------------------- the stories
# lead tiles (3 across) then two rows of five
LEADS = [
    dict(kicker="GAZA · CONFLICT", chip="REPORTED", t="06:10", place="Gaza",
         hl="Placeholder lead one: the day's biggest story in one line",
         dek="Two lines of sourced fact, named and dated, replacing this text once the day's wire is read.",
         why="Why it matters: the consequence, in one clause.",
         conf="named source", scene="flood", accent="#8E1B1B", n=43),
    dict(kicker="EVERYWHERE · MARKETS", chip="CONFIRMED", t="09:05", place="Markets",
         hl="Placeholder lead two: the second story of the day",
         dek="A sentence or two of fact with the figure that carries the story.",
         why="Why it matters: who is exposed.",
         conf="confirmed", scene="tanker", accent="#5A3A1E", n=12),
    dict(kicker="THE DAY · POLITICS", chip="REPORTED", t="11:40", place="Politics",
         hl="Placeholder lead three: the third story of the day",
         dek="The one figure a reader should leave the page with, in plain words.",
         why="Why it matters: what changes next.",
         conf="official", scene="ballot", accent="#1F4B3C", n=9),
]

TILES = [
    dict(kicker="NIGERIA · ATTACK", chip="CLAIM", t="03:20", hl="Placeholder tile four", dek="Sourced fact in one line.", conf="local official", scene="attack", accent="#7A2E1E", n=5),
    dict(kicker="SOUTH CHINA SEA · DISPUTE", chip="REPORTED", t="04:15", hl="Placeholder tile five", dek="Sourced fact in one line.", conf="named source", scene="ship", accent="#17415A", n=5),
    dict(kicker="CHINA · CLIMATE", chip="CONFIRMED", t="05:30", hl="Placeholder tile six", dek="Sourced fact in one line.", conf="confirmed", scene="sun", accent="#A0560F", n=4),
    dict(kicker="IRAN · ENERGY", chip="REPORTED", t="06:40", hl="Placeholder tile seven", dek="Sourced fact in one line.", conf="agency", scene="tanker", accent="#5A3A1E", n=6),
    dict(kicker="INDIAN OCEAN · AVIATION", chip="REPORTED", t="07:05", hl="Placeholder tile eight", dek="Sourced fact in one line.", conf="family", scene="plane", accent="#2A4A6B", n=10),
    dict(kicker="BRAZIL · CULTURE", chip="CONFIRMED", t="07:50", hl="Placeholder tile nine", dek="Sourced fact in one line.", conf="police", scene="frame", accent="#6B4A2A", n=6),
    dict(kicker="AUSTRALIA · TECH", chip="CONFIRMED", t="08:25", hl="Placeholder tile ten", dek="Sourced fact in one line.", conf="confirmed", scene="phone", accent="#1F4B3C", n=8),
    dict(kicker="VATICAN · SOCIETY", chip="REPORTED", t="09:10", hl="Placeholder tile eleven", dek="Sourced fact in one line.", conf="official", scene="cross", accent="#4A2C5C", n=7),
    dict(kicker="TÜRKİYE · DISASTER", chip="REPORTED", t="10:00", hl="Placeholder tile twelve", dek="Sourced fact in one line.", conf="agency", scene="rubble", accent="#8A3B12", n=6),
    dict(kicker="INDONESIA · ECONOMY", chip="CONFIRMED", t="12:15", hl="Placeholder tile thirteen", dek="Sourced fact in one line.", conf="confirmed", scene="market", accent="#3B4A1F", n=4),
]

STATS = [
    ("1.4m", "in flooded camps", True),
    ("~80", "dead, Nigeria", False),
    ("26.6°C", "December record", False),
    ("2×", "water cannon in a day", False),
    ("35", "dated stories", False),
    ("24", "countries", False),
]

RAIL = [("00:07", "Bolsonaro out"), ("03:50", "water cannon"), ("05:55", "Hormuz"),
        ("06:16", "Gaza strike"), ("08:25", "Meta purge"), ("09:40", "MH370"),
        ("10:17", "26.6°C"), ("12:49", "Nigeria"), ("14:05", "the Pope")]

ALSO = [
    ("00:46", "Placeholder brief one for the tail list", 4),
    ("01:49", "Placeholder brief two for the tail list", 5),
    ("02:59", "Placeholder brief three for the tail list", 4),
    ("03:01", "Placeholder brief four for the tail list", 4),
    ("05:15", "Placeholder brief five for the tail list", 3),
    ("06:05", "Placeholder brief six for the tail list", 4),
    ("06:24", "Placeholder brief seven for the tail list", 6),
    ("07:17", "Placeholder brief eight for the tail list", 7),
    ("07:39", "Placeholder brief nine for the tail list", 7),
    ("08:14", "Placeholder brief ten for the tail list", 11),
    ("10:05", "Placeholder brief eleven for the tail list", 5),
    ("10:19", "Placeholder brief twelve for the tail list", 21),
    ("13:03", "Placeholder brief thirteen for the tail list", 5),
    ("13:14", "Placeholder brief fourteen for the tail list", 5),
    ("13:30", "Placeholder brief fifteen for the tail list", 5),
]

DATE_CHECK = "Date check: nothing from Sunday 6 December appears except where the page says background"
LEGEND = "Reported <b>&middot;</b> Confirmed <b>&middot;</b> Claim &mdash; as the day's dispatches put it. A record, not a forecast."

PINS = [("1", 34.5, 31.5), ("2", 8.7, 9.0), ("3", 114.0, 12.0), ("4", 121.5, 31.2),
        ("5", 56.3, 26.6), ("6", 90.0, -35.0), ("7", -46.6, -23.5), ("8", 151.2, -33.9),
        ("9", 12.5, 41.9), ("10", 35.2, 39.0), ("11", 106.8, -6.2), ("12", 30.5, 50.4)]

INTRO = ("Thirteen tiles for one day, in the order the world reported it: the day's lead story first, "
         "then the second and third, then ten more from six continents, every one of them dated and sourced.")


def lead_html(d, i):
    return (
        f'<article class="tile lead" style="--accent:{d["accent"]}">'
        f'<div class="band"><svg viewBox="0 0 360 76" preserveAspectRatio="none">{S[d["scene"]]}</svg>'
        f'<span class="no">{i:02d}</span><span class="chip">{d["chip"]}</span></div>'
        f'<div class="body"><span class="kicker">{d["kicker"]} &middot; {d["t"]} UTC</span>'
        f'<h3>{d["hl"]}</h3><p>{d["dek"]}</p>'
        f'<span class="why">{d["why"]}</span>'
        f'<span class="meta">{DATE_LINE.title()} &middot; {d["conf"]} &middot; {d["n"]} outlets</span></div></article>')


def tile_html(d, i):
    why = f'<span class="why">{d["why"]}</span>' if d.get("why") else ""
    return (
        f'<article class="tile" style="--accent:{d["accent"]}">'
        f'<div class="band"><svg viewBox="0 0 360 76" preserveAspectRatio="none">{S[d["scene"]]}</svg>'
        f'<span class="no">{i:02d}</span><span class="chip">{d["chip"]}</span></div>'
        f'<div class="body"><span class="kicker">{d["kicker"]}</span>'
        f'<h3>{d["hl"]}</h3><p>{d["dek"]}</p>'
        f'{why}'
        f'<span class="meta">{d["t"]} UTC &middot; {d["conf"]} &middot; {d["n"]} outlets</span></div></article>')


def stat_html():
    out = []
    for v, label, hot in STATS:
        cls = "stat hot" if hot else "stat"
        out.append(f'<div class="{cls}"><span class="v">{v}</span><span class="l">{label}</span></div>')
    return "".join(out)


leads = "".join(lead_html(d, i) for i, d in enumerate(LEADS, 1))
tiles = "".join(tile_html(d, i) for i, d in enumerate(TILES, 4))
stats = stat_html()
rail = "".join(f'<div class="tick"><span class="tt">{t}</span><span class="tl">{l}</span></div>' for t, l in RAIL)
also = "".join(f'<li><span class="t">{t}</span><span>{h}</span></li>' for t, h, n in ALSO)

W, H = 1010.0, 372.0
LAT_TOP, LAT_BOT = 84.0, -46.0


def proj(lon, lat):
    return (lon + 180) / 360 * W, (LAT_TOP - lat) / (LAT_TOP - LAT_BOT) * H


MAP_PINS_SVG = "".join(
    '<g><circle cx="%.1f" cy="%.1f" r="30" fill="#FFFDF6"/><circle cx="%.1f" cy="%.1f" r="23" fill="#D62828"/>'
    '<text x="%.1f" y="%.1f" text-anchor="middle" font-family="Liberation Serif" font-weight="700" font-size="29" fill="#fff">%s</text></g>'
    % (x, y, x, y, x, y + 10, n) for n, lon, lat in PINS for x, y in [proj(lon, lat)]
)
if MAP_PATHS.exists():
    MAP_SVG = '<g class="land">' + MAP_PATHS.read_text() + "</g><g>" + MAP_PINS_SVG + "</g>"
else:
    MAP_SVG = '<g class="land">' + '<rect x="1" y="1" width="1008" height="370" fill="none" stroke="#D8D4C8" stroke-width="2"/>' + "</g>" + MAP_PINS_SVG

HTML = """<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><style>
*{box-sizing:border-box;margin:0;padding:0}
body{width:1024px;height:1024px;overflow:hidden;background:#FFFDF6;color:#141414;
  font-family:"Liberation Serif","Times New Roman",Georgia,serif;display:flex;flex-direction:column}
.mast{background:#101F45;color:#F3E7C6;padding:9px 18px 8px}
.mast .rule{display:flex;justify-content:space-between;gap:10px;font-size:10.2px;letter-spacing:1.3px;
  text-transform:uppercase;color:#C9BFA0;white-space:nowrap}
.mast .rule span:nth-child(2){flex:1;text-align:center;overflow:hidden;text-overflow:ellipsis}
h1{font-weight:700;font-size:43px;line-height:0.92;letter-spacing:-0.5px;-webkit-text-stroke:0.6px #FFFDF6;
  text-transform:uppercase;margin-top:2px;color:#FFFDF6}
h1 b{color:#E0B84A;font-weight:700;font-style:italic;margin-left:5px}
.mast .sub{display:flex;justify-content:space-between;align-items:flex-end;gap:14px;margin-top:3px}
.mast p{font-size:11.2px;line-height:1.32;color:#D9CFB3;max-width:700px}
.stories{background:#E0B84A;color:#101F45;font-size:10px;text-transform:uppercase;letter-spacing:1.6px;
  padding:2px 9px;white-space:nowrap;text-align:center;line-height:1.25}
.stories b{display:block;font-size:23px;letter-spacing:0;font-weight:700}
.stats{display:flex;border-bottom:2px solid #141414;background:#F6F3EA}
.stat{flex:1;padding:5px 8px 6px;border-left:1px solid #CFCBBE;display:flex;flex-direction:column;gap:1px}
.stat:first-child{border-left:none}
.stat .v{font-size:23px;font-weight:700;letter-spacing:-0.6px;line-height:1;color:#101F45}
.stat .l{font-size:9.4px;letter-spacing:0.9px;text-transform:uppercase;color:#5A5A5A}
.stat.hot{background:#D62828;color:#fff}
.stat.hot .v,.stat.hot .l{color:#fff}
.rail{display:flex;align-items:stretch;border-bottom:1px solid #D8D4C8;background:#F0EDE3}
.rail .cap{background:#101F45;color:#F3E7C6;font-size:9.4px;text-transform:uppercase;letter-spacing:1.8px;
  padding:5px 9px;display:flex;align-items:center;white-space:nowrap}
.tick{flex:1;padding:3px 5px 4px;border-left:1px solid #CFCBBE;display:flex;flex-direction:column}
.tick:first-of-type{border-left:none}
.tt{font-size:10.2px;font-weight:700;color:#101F45;line-height:1.1}
.tl{font-size:8.8px;line-height:1.15;color:#3A3A3A}
.grid{flex:1;display:grid;grid-template-columns:repeat(15,1fr);grid-auto-rows:1fr;
  gap:6px;padding:7px 18px 0}
.tile{grid-column:span 3;background:#fff;border:1px solid #D8D4C8;display:flex;flex-direction:column;overflow:hidden}
.tile.lead{grid-column:span 5}
.band{height:56px;background:var(--accent);position:relative;overflow:hidden;flex:none}
.tile.lead .band{height:64px}
.band svg{position:absolute;inset:0;width:100%;height:100%;display:block}
.band .no{position:absolute;top:3px;left:5px;color:#fff;background:rgba(0,0,0,0.42);
  font-size:9.6px;letter-spacing:1px;padding:0 4px;z-index:2}
.band .chip{position:absolute;bottom:3px;right:5px;background:rgba(0,0,0,0.42);color:#fff;
  font-size:8.2px;letter-spacing:1.2px;text-transform:uppercase;padding:0 4px;z-index:2}
.body{padding:4px 6px 5px;display:flex;flex-direction:column;gap:2px;flex:1}
.kicker{font-size:8.6px;font-weight:700;text-transform:uppercase;letter-spacing:0.9px;color:var(--accent)}
.tile h3{font-size:12.4px;line-height:1.14;font-weight:700;letter-spacing:-0.1px}
.tile.lead h3{font-size:16px;line-height:1.1}
.tile p{font-size:9.5px;line-height:1.26;color:#4A4A4A}
.tile.lead p{font-size:10.4px}
.why{font-size:8.8px;line-height:1.2;color:#101F45;font-style:italic}
.meta{margin-top:auto;font-size:8.2px;letter-spacing:0.7px;text-transform:uppercase;color:#8A8A8A}
.bottom{display:flex;gap:14px;padding:6px 18px 0;border-top:1px solid #D8D4C8;margin:6px 18px 0;
  padding-left:0;padding-right:0}
.also{flex:1}
.also h4,.map h4{font-weight:700;font-size:10.4px;text-transform:uppercase;letter-spacing:1.4px;
  color:#D62828;margin-bottom:2px}
.also ul{list-style:none;columns:3;column-gap:12px}
.also li{font-size:9.2px;line-height:1.26;color:#2A2A2A;display:flex;gap:4px;margin-bottom:1.5px;break-inside:avoid;
  min-width:0;overflow-wrap:anywhere}
.also li>*:last-child{min-width:0}
.also .t{font-size:8.4px;color:#8A8A8A;flex:none}
.map{width:300px}
.map svg{width:300px;height:118px;overflow:hidden}
.map .land{fill:#D8D4C8}
footer{display:flex;justify-content:space-between;gap:14px;background:#101F45;color:#D9CFB3;
  font-size:9.4px;text-transform:uppercase;letter-spacing:1.1px;padding:4px 18px;margin-top:5px}
footer b{color:#E0B84A;font-weight:700}
</style></head><body>
<div class="mast">
  <div class="rule"><span>The World In One Day</span><span>__DATE__ &middot; all times UTC &middot; dated and sourced</span><span>__DISPATCH__</span></div>
  <div class="sub">
    <div><h1>Monday 7 December <b>2026</b></h1><p>__INTRO__</p></div>
    <div class="stories"><b>35</b>dated stories</div>
  </div>
</div>
<div class="stats">__STATS__</div>
<div class="rail"><span class="cap">The day in UTC</span>__RAIL__</div>
<div class="grid">__LEADS____TILES__</div>
<div class="bottom">
  <div class="also"><h4>Also on Monday 7 December</h4><ul>__ALSO__</ul></div>
  <div class="map"><h4>Where it happened</h4>
    <svg viewBox="0 0 1010 372" preserveAspectRatio="xMidYMid meet">__MAP__</svg>
  </div>
</div>
<footer><span>__DATECHECK__</span><span>__LEGEND__</span></footer>
</body></html>
"""

html = (HTML.replace("__DATE__", DATE_LINE).replace("__DISPATCH__", DISPATCH)
        .replace("__INTRO__", INTRO).replace("__STATS__", stats).replace("__RAIL__", rail)
        .replace("__LEADS__", leads).replace("__TILES__", tiles)
        .replace("__ALSO__", also).replace("__MAP__", MAP_SVG)
        .replace("__DATECHECK__", DATE_CHECK).replace("__LEGEND__", LEGEND))
OUT.write_text(html)
print("tiles", len(LEADS) + len(TILES), "also", len(ALSO), "->", OUT, len(html))
