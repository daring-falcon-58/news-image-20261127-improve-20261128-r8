# stories_r8.py — the 50 stories of Friday 27 November 2026 (round 8)
# Written fresh for r8. Retained rows carry r7b's multi-source verification
# (see r7b README + research/); the 4 NEW rows + the Black Friday update
# were verified fresh by this builder (research/verified-stories-r8.md).
# Rule: every row happened or was FIRST REPORTED on Friday 27 Nov 2026
# (any time zone). Counts are asserted by check_counts() and printed.
# place = dateline place/area of the story; field = subject field.

BIG = [
    # (headline, sub, place, field, chip, art)
    ("EU SUMMIT: NO DEAL",
     "No deal on \u20ac1.58tn budget or \u20ac45bn loan; 24 of 27 back it. Resume Dec 17\u201318.",
     "EU", "Politics", "EUROPE", "table"),
    ("GAZA: 19 KILLED IN 48H",
     "Strikes go on despite the ceasefire; toll since it began 1,705; total 74,772.",
     "Gaza", "Conflict", "MIDDLE EAST", "skyline"),
    ("WALL ST CLOSES UP",
     "Dow 50,775 +1.2%, S&P 7,298 +1.6%, Nasdaq 24,130 +2.3%. Best week since 2022.",
     "USA", "Markets", "USA", "exchange"),
    ("ASIA SURGES",
     "Kospi +4.3%, Nikkei +2.1%, Shanghai +3.7%, Hang Seng +2.1% at the close.",
     "East Asia", "Markets", "ASIA", "asia"),
    ("NZ COALITION 65\u201365",
     "Final count: coalition one seat short of a majority. Opportunity is kingmaker.",
     "New Zealand", "Politics", "OCEANIA", "parliament"),
    ("BLACK FRIDAY $9.7BN BY 6:30PM",
     "Online sales hit $9.7bn by 6:30pm ET, +12.8% on last year; on track for $13bn+.",
     "USA", "Retail", "USA", "bags"),
]

SMALL = [
    # (headline, sub, place, field, icon, icon_colour)
    ("ECB: DE COS TO LEAD", "Spain's de Cos tipped as next ECB president.",
     "Spain", "Economy", "\u20ac", "gold"),
    ("DRONE OVER LATVIA", "Unidentified drone enters Latvian airspace.",
     "Latvia", "Conflict", "\u2726", "grey"),
    ("RUSSIA FIRES 155 DRONES", "110 downed; 1 killed, 9 hurt.",
     "Russia", "Conflict", "\u2739", "red"),
    ("ZELENSKY TO BBC", "US 'too focused' on Middle East, he says.",
     "Ukraine", "Diplomacy", "\u2630", "grey"),
    ("TESLA FILES TO BUY EMAG", "German cartel filing.",
     "Germany", "Business", "\u2302", "blue"),
    ("TOKYO CPI 2.9%", "16-month high; BOJ hike case grows.",
     "Japan", "Economy", "\u00a5", "gold"),
    ("INDIA\u2013US DEAL NEAR", "Deal nearing completion, says Goyal.",
     "India", "Trade", "\u2691", "orange"),
    ("CHINA PROFITS", "Up 20.1% y/y in Oct, fastest in 5 months.",
     "China", "Economy", "\u25ae\u25ae", "blue"),
    ("KOREA SENDS 6 HOME", "Seoul repatriates 6 North Koreans by sea.",
     "South Korea", "Diplomacy", "\u2693", "blue"),
    ("GOLD $3,639", "Silver $43.17; late print 19:10 UTC.",
     "Global", "Markets", "\u25a0", "gold"),
    ("BRENT ~$96.56", "WTI $85.15; OPEC+ meets Sunday.",
     "Global", "Energy", "\u25cf", "black"),
    ("BEARS 39\u201335 LIONS", "Williams TD with 3 seconds left, Fri UTC.",
     "USA", "Sport", "\u25c9", "brown"),
    ("HAMAS SON SURVIVES", "Hamas chief's last surviving son escapes dawn strike; family hurt.",
     "Gaza", "Conflict", "\u2605", "red"),
    ("8 DEAD ON CANARY BOAT", "Boat with ~100 rescued off El Hierro; arrivals at record pace.",
     "Spain", "Migration", "\u26b5", "blue"),
    ("NIGERIA: 17 KILLED", "Gunmen raid Plateau village; police confirm 17 dead, 4 hurt.",
     "Nigeria", "Conflict", "\u2716", "red"),
    ("FLOTILLA TURNS BACK", "Libya-bound Russian convoy reverses after Ukraine sinks warship.",
     "Libya", "Conflict", "\u2693", "grey"),
]

LISTED = [
    # (one-liner, place, field)
    ("Spain votes Sunday \u2014 campaign ends Friday", "Spain", "Politics"),
    ("Abu Dhabi talks end with no breakthrough", "Abu Dhabi", "Diplomacy"),
    ("Trump backs Iraq PM's drive for state control", "Iraq", "Politics"),
    ("Bitcoin ~$61,600 as ~$7bn of options expire today", "Global", "Markets"),
    ("Amazon workers strike in 20+ countries on Black Friday", "Global", "Labour"),
    ("Hunger to worsen in 16 hotspots \u2014 FAO/WFP", "Global", "Humanitarian"),
    ("Erdogan ratifies Turkey's Mecca defence pact", "Turkey", "Diplomacy"),
    ("Eurozone sentiment falls to 95.8, lowest since June", "Eurozone", "Economy"),
    ("Sensex closes \u2212989 at 83,339; Nifty \u22121.07%", "India", "Markets"),
    ("Poland signs $300m Palantir AI deal", "Poland", "Tech"),
    ("Italy edge Fiji 23\u201321 in rugby playoff", "Italy", "Sport"),
    ("Brazil stun USA 92\u201388 in FIBA qualifier", "Brazil", "Sport"),
    ("France CPI 2.9%: inflation cools in November", "France", "Economy"),
    ("Spain CPI 4.1%: inflation falls in November", "Spain", "Economy"),
    ("German parliament passes \u20ac556bn 2027 budget", "Germany", "Politics"),
    ("CPTPP opens accession talks with UAE, Indonesia, Philippines", "Asia-Pacific", "Trade"),
    ("S. Africa court dismisses two NHI Act challenges", "South Africa", "Law"),
    ("Kenya ex-governor Obado jailed 25 years for murder", "Kenya", "Law"),
    ("Mexico files complaint over DEA tip line", "Mexico", "Law"),
    ("FTSE 100 posts best week in 8 months, +3.4%", "UK", "Markets"),
    ("NBA Cup: Spurs 99\u201396 Lakers, reach quarter-finals", "USA", "Sport"),
    ("Copper jumps 6.5% intraday, most since January", "Global", "Markets"),
    ("Hackers breach USAF Cloud One platform \u2014 Reuters", "USA", "Cyber"),
    ("Entain nears A$185m settlement with AUSTRAC", "Australia", "Business"),
    ("OR Tambo airport power cut hits domestic flights", "South Africa", "Transport"),
    ("Johannesburg picks Mashaba as mayor in ANC deal", "South Africa", "Politics"),
    ("US pushed Venezuela, Iraq to quit OPEC, Reuters", "Venezuela", "Energy"),
    ("Indonesia arrests 3 over share manipulation", "Indonesia", "Law"),
]

TIMELINE = [
    ("00:30", "EU NO DEAL"),
    ("02:33", "ASIA OPENS"),
    ("04:44", "6 KOREANS HOME"),
    ("08:00", "155 DRONES"),
    ("12:15", "NIGERIA 17 KILLED"),
    ("13:21", "TESLA FILES"),
    ("14:30", "WALL ST OPENS"),
    ("19:10", "GOLD $3,639"),
    ("21:00", "WALL ST CLOSES"),
    ("23:30", "BLACK FRIDAY $9.7BN"),
]

NOT_THIS_DAY = ("the Kuwait drone strike \u00b7 the Jazan refinery hit \u00b7 "
                "the Cairo fire \u00b7 US chip curbs \u2014 all 25\u201326 Nov. "
                "None of them lead here.")

DATE_CHECK = ("LEFT OUT AFTER VERIFICATION: Altria/Imperial bid (Thu) \u00b7 "
              "Binance recovery (Thu) \u00b7 US chip curbs (Thu) \u00b7 Kuwait strike (Thu) \u00b7 "
              "Jazan refinery (Thu) \u00b7 Thanksgiving storm (Thu) \u00b7 Cairo fire (Wed) \u00b7 "
              "SpaceX satellites (25 Nov) \u00b7 birthright ruling (Wed 25 Nov) \u00b7 Canary "
              "toll 14 (Sat update; Fri said 8) \u00b7 Nigeria toll 19 (residents; police: 17).")

MAP_PINS = [
    # (label, x_frac, y_frac) on the map strip
    ("BRUSSELS", 0.475, 0.18),
    ("GAZA CITY", 0.545, 0.38),
    ("NEW YORK", 0.20, 0.30),
    ("SHANGHAI", 0.82, 0.32),
    ("WELLINGTON", 0.935, 0.72),
    ("LAGOS", 0.49, 0.55),
]


def check_counts():
    total = len(BIG) + len(SMALL) + len(LISTED)
    places = set()
    fields = set()
    for _h, _s, p, f, _c, _a in BIG:
        places.add(p)
        fields.add(f)
    for _h, _s, p, f, _i, _col in SMALL:
        places.add(p)
        fields.add(f)
    for _t, p, f in LISTED:
        places.add(p)
        fields.add(f)
    assert total == 50, f"total stories {total} != 50"
    assert len(BIG) == 6 and len(SMALL) == 16 and len(LISTED) == 28
    assert len(TIMELINE) == 10
    return total, len(places), len(fields), sorted(places), sorted(fields)


if __name__ == "__main__":
    print(check_counts())
