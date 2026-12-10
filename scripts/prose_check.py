# Prose check for the business-writer skill.
# Usage: python3 prose_check.py <draft file> [--today d-mmm-yyyy]
# Hits marked "(review)" are prompts to read in context. Other hits are rule breaks.
import re, sys, datetime, calendar

args = sys.argv[1:]
today = datetime.date.today()
if "--today" in args:
    i = args.index("--today")
    today = datetime.datetime.strptime(args[i + 1], "%d-%b-%Y").date()
    del args[i:i + 2]
raw = open(args[0], encoding="utf-8").read()

raw = re.sub(r"```.*?```", "", raw, flags=re.S)
raw_for_bold = raw
SRC = list(re.finditer(r"(?im)^\s*(?:#+\s*)?(?:\*\*)?\s*(?:sources|references|sources and references)\s*:?\s*(?:\*\*)?\s*:?\s*$", raw))
if SRC: raw = raw[:SRC[-1].start()]                            # the last Sources section holds citations, not prose
APP = re.search(r"(?im)^\s*#+\s*appendix\b.*$", raw)
if APP: raw = raw[:APP.start()]                             # the appendix holds data; check its figures by reading (N9)
raw = re.sub(r"https?://\S+", " LINK ", raw)

bold_frag = [m.group(0) for m in re.finditer(r"(?m)^\s*(?:[-*•]\s+)?\*\*([^*\n]{1,40}?)[.:]\*\*", raw) if len(m.group(1).split()) <= 3]
# TK tags: report malformed ones, then replace correct ones with a single word.
TK_OK = r"\[TK - [^\]]+\]"
malformed = [t for t in re.findall(r"\[\s*tk[^\]]*\]", raw, flags=re.I) if not re.fullmatch(TK_OK, t)]
malformed += re.findall(r"(?<!\[)\bTK\s*:[^.?!\n]*", raw, flags=re.I)
malformed += [t for t in re.findall(TK_OK, raw) if t.count("?") > 1 or (re.search(r",? and (?:who|what|when|where|which|how many)\b", t) and not re.search(r"(?i)(?:source|system|report).*(?:period|when|date)|(?:who|owner).*(?:date|when|finish)|(?:date|day|when).*(?:who|owner)", t))]  # T2: one question per tag
malformed += [m.group(0)[:60] for m in re.finditer(TK_OK + r"\s+(?:owns|is|was|will|has|leads|runs)\b", raw)]  # T3: never the subject
NUMQ = r"(?i)how (?:many|much|long)|what (?:was|is|were|are|will)\b[^?]*\b(?:rate|number|count|cost|percent|share|figure|total|size|amount|value|revenue|time)\b|\bby how much\b"
def tk_word(m): return "TKNUM" if re.search(NUMQ, m.group(0)) else "TK"
raw = re.sub(TK_OK + r"(?=\s+[A-Z])", lambda m: tk_word(m) + ".", raw)  # a tag before a new sentence ends the sentence
raw = re.sub(TK_OK, tk_word, raw)

# Build blocks: a blank line, heading, list item or table row starts a new block. Table rows are skipped.
blocks, cur, cells, unpunct, headings = [], [], [], [], set()
def flush():
    global cur
    if cur: blocks.append(" ".join(cur)); cur = []
for line in raw.splitlines():
    st = line.strip()
    if st.startswith("|"):
        flush()
        if not re.fullmatch(r"[|:\-\s]+", st):
            cells += [c.strip() for c in st.strip("|").split("|") if c.strip()]
        continue
    if not st:
        flush(); continue
    if st.startswith("#"):
        flush(); blocks.append(st.strip("# \t")); headings.add(len(blocks) - 1); continue
    item = re.match(r"^\s*(?:[-+*•]|\d+[.)])\s+(.*)", line)
    if item:
        flush(); cur = [item.group(1).strip()]
        if not re.search(r"(?:[.?!:\]\"”]|\bTK\.?)\s*$", st): unpunct.append(item.group(1).strip())
    else:
        cur.append(st)
flush()

# Protect dots that do not end a sentence: abbreviations, initials, and dots inside quotes.
STARTERS = set("The A An We It This That These Those Our They He She In On At For But And So If When Then As After Before Each Every No Costs Sales Revenue".split())
ABBR = r"\b(Dr|Mr|Mrs|Ms|St|Inc|Ltd|Co|Corp|No|Jr|Sr|Mt|Ft)\."
def protect(b):
    b = re.sub(ABBR, r"\1<DOT>", b)
    # An initial is a capital letter and a dot, followed by a capitalized name, and not preceded by
    # another capitalized word ("Plan B. The" is a sentence end; "with A. B. Owner" is a name).
    out, pos = [], 0
    for m in re.finditer(r"\b([A-Z])\.(?=\s+[A-Z])", b):
        before = b[:m.start()].rstrip()
        prev = re.findall(r"(\S+)$", before)
        prev = prev[0] if prev else ""
        nxt = re.match(r"\.\s+(\w+)", b[m.start() + 1:])
        nxt = nxt.group(1) if nxt else ""
        starts_sentence = nxt in STARTERS
        is_initial = (not prev) or prev.endswith("<DOT>") or prev.endswith(",") or prev.endswith(":") or prev[:1].islower() or prev in ("(",) or (prev[:1].isupper() and not starts_sentence)
        out.append(b[pos:m.start()]); out.append(m.group(1) + ("<DOT>" if is_initial else "."))
        pos = m.end()
    out.append(b[pos:]); b = "".join(out)
    b = re.sub(r"\"[^\"]*\"|“[^”]*”", lambda q: re.sub(r"([.?!])", r"\1<Q>", q.group(0)), b)
    return b

heading_texts = {blocks[i] for i in headings}
sentences = []
for b in blocks:
    b = protect(re.sub(r"[*`>_]", " ", b))
    for s in re.split(r"(?:(?<=[.?!][\"”)])|(?<=[.?!]))\s+(?=[A-Z0-9\[\"“(‘'])", b):
        if s.strip():
            sentences.append(s.replace("<DOT>", ".").replace("<Q>", "").strip())

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
MON = "|".join(MONTHS)
FULL = "January|February|March|April|June|July|August|September|October|November|December"
ANYMON = rf"(?:{FULL}|{MON})"
OK_DAY = rf"\b(\d{{1,2}})-({MON})-(\d{{4}})\b"
OK_MONTH = rf"(?<![\w-])({MON})-(\d{{4}})\b"
OK_QTR = r"\bQ([1-4]) (\d{4})\b"
OK_FYQ = r"\bQ[1-4] FY\d{4}\b"

def mask(s):
    s = re.sub(r"\"[^\"]*\"|“[^”]*”|‘[^’]*’|(?<!\w)'[^']{2,}'(?!\w)", " QUOTE ", s)
    s = re.sub(OK_DAY, " DATE ", s)
    s = re.sub(OK_MONTH, " DATE ", s)
    s = re.sub(OK_QTR, " DATE ", s)
    s = re.sub(OK_FYQ, " DATE ", s)
    s = re.sub(r"\b(?:port|version|v|ID|code|model|ISO|RFC|SOC|CVE|Section|Article|Form|Rule|room|line|step|item)\s*[-#]?\s*\d[\d.-]*", " IDNUM ", s, flags=re.I)
    return s

COUNT_NOUNS = r"users|customers|people|employees|accounts|units|orders|tickets|items|records|calls|visits|sessions|transactions|devices|stores|sites|vulnerabilities|endpoints|servers|files|rows|hosts|licenses|seats|jobs|members|partners|vendors|cases"
FIXED = r"no longer|large language models?|large-scale|small business(?:es)?|major (?:version|release|incident)|strong password|large cap|small cap|(?:high|medium|low) confidence|confidence(?: in [\w ]+?)? is (?:high|medium|low)|high school|low-code|high availability"
SIZE = r"\b(?:significant(?:ly)?|substantial(?:ly)?|strong(?:ly)?|huge|rapid(?:ly)?|major|large|big|small|dramatic(?:ally)?|sharp(?:ly)?|massive|tremendous|better|worse|improved|modest(?:ly)?|considerabl[ey]|high(?:er)?|low(?:er)?|few(?:er)?|slight(?:ly)?|a lot|notabl[ey]|meaningful(?:ly)?|solid|healthy|impressive|(?<!the )most(?! (?:important|urgent|recent|common))|longer|shorter|faster|slower|more|less)\b"
MEASURE = r"\bTKNUM\b|\d[\d,.]*\s+(?:[a-z]+\s+)?[a-z]+s\b|\d[\d,.]*\s*(?:%|percentage points?|basis points?|times|days?|hours?|minutes?|weeks?|months?|years?|million|billion|thousand|seconds?)|[$€£]\s?\d|\bfrom\s+[$€£]?\d|\d[\d,.]*\s+(?:to|of)\s+[$€£]?\d"

checks = {  # name: (pattern, case-insensitive?)
    "latin": (r"(?<!\w)(?:e\.g\.|i\.e\.|etc\.?|vs\.?|viz\.|cf\.|et al\.?)(?!\w)|\b(?:versus|via|ad hoc|per se)\b", False),
    "word pairs (review)": (r"(?:(?:^|,\s+)[Aa]s\b(?!\s+(?:well|of|a|an|part|many|much|soon|long|far|follows|shown|needed|planned|expected|noted|described)\b)|\b(?:could|due to|just|once)\b|(?<=\s)as\s+(?:the\s+|our\s+|its\s+|their\s+)?\w+\s+\w+ed\b|\bsince\b(?!\s+(?:\d|DATE|last|the last|the start|then|launch|our last))|(?-i:\bmay\b))", True),
    "vague": (r"\b(?:somewhat|fairly|relatively|arguably|perhaps|probably|maybe|seems?|appears? to|it appears|tends? to|various|numerous|(?<!as )many|some|several|roughly|approximately|approx\.?|around(?=\s+[$€£]?\d)|often|usually|generally|largely|likely|quickly|a number of|a bunch|decent|steady|full speed|soon|around(?=\s+DATE)|(?:about|nearly|almost)(?=\s+[$€£]?\d)|over(?=\s+[$€£]?\d)(?!\s+\d+\s+(?:days?|weeks?|months?|quarters?|years?)\b)|recently|shortly|a handful|dozens|lots of|a majority|hopefully|clearly|obviously|basically|essentially|quite|very|really|a bit|kind of|sort of)\b", True),
    "filler": (r"\b(?:delve|landscape|game[- ]changer|it is important to note|in today's fast-paced world|leverage|robust|seamless|unlock|in order to|due to the fact that|not only|crucial|pivotal|transformative|load-bearing|connective tissue)\b|\b(?:it|this|that)(?:'s| is) not [^.,;]+[,;]\s*(?:it|this|that)(?:'s| is)\b", True),
    "unsourced": (r"\b(?:experts (?:say|agree|believe)|studies show|it is believed|research suggests|many believe|analysts say|sources say|industry (?:surveys|reports|data|research))\b", True),
    "dash": (r"—|\s–\s|\s-\s|--", False),
    "question (review)": (r"\?\s*$", False),
    "fragment label (review)": (r"(?:^|[.?!]\s+)[A-Z][\w/]*(?:\s+[\w/]+){0,2}:\s", False),
    "wrong date format": ("|".join([
        rf"\b{ANYMON}\.?\s+\d{{1,2}}(?:st|nd|rd|th)?\b",              # March 3, 2026 / December 20
        rf"\b\d{{1,2}}(?:st|nd|rd|th)?\s+{ANYMON}\b",                 # 3 March 2026
        r"\b\d{1,2}/\d{1,2}/\d{2,4}\b|\b\d{4}-\d{2}-\d{2}\b",        # 3/4/2026, 2026-03-04
        rf"\b\d{{1,2}}-(?:{FULL})-\d{{2,4}}\b",                       # 1-March-2026
        rf"\b\d{{1,2}}-(?:{MON})-\d{{2}}\b(?!\d)",                    # 1-Mar-26
        rf"\b0\d-(?:{MON})-\d{{4}}\b",                                # 01-Mar-2026
        rf"\b\d{{1,2}}-(?:{MON})\b(?!-\d)",                           # 1-Mar
        rf"\b{ANYMON}\.?,?\s+(?:of\s+)?\d{{4}}\b",                    # March 2026, Mar 2026
        rf"\b(?:{FULL})-\d{{4}}\b",                                   # March-2026
        r"\bQ[1-4](?:-|'|’|\s+of\s+)\d{2,4}\b|\b[1-4]Q\d{2,4}\b|\bQ[1-4]\s+\d{2}\b(?!\d)|\bQ[1-4]\s+FY\d{2}\b(?!\d)",
        rf"\b(?:{FULL}|{MON})\b(?![-\s,.]*\d)",                        # a month with no year
        r"\bQ[1-4]\b(?!\s+(?:FY)?\d)",                                   # a quarter with no year
        r"\b(?:end|start|beginning|middle|mid|early|late)(?:\s+of)?[-\s]+(?:Q[1-4]\b|DATE)",  # end of Q1 2027
        r"(?<!calendar year )(?<!fiscal year )(?<!FY)(?<!Q[1-4] )(?<!-)\b(?:19|20)\d\d\b(?![-/])(?=\s+(?:revenue|sales|costs?|budget|plan|results|target|figures?|forecast)\b)|\b(?:in|by|during|before|after|until|for|of|through|throughout)\s+(?:19|20)\d\d\b(?![-/])|\b(?:first|second) half of\b|\bfrom now\b|\bin the coming (?:days|weeks|months)\b|\bin the near future\b|\byear-end\b|\bend of (?:the )?year\b|\bthe \d{1,2}(?:st|nd|rd|th)\b|\btomorrow\b|\byesterday\b|\b\d+\s*[-–]\s*\d+\s+(?:days|weeks|months)\b|\b(?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday)\b|(?i:\b(?:spring|summer|autumn|fall|winter)\s+(?:of\s+)?\d{4}\b|\b(?:next|later this|this) (?:spring|summer|autumn|fall|winter)\b)|\b(?:next|last|this|coming)\s+(?:quarter|month|year|week)\b|\blater this (?:quarter|month|year)\b|\bend of (?:the )?(?:quarter|month|year)\b",
        r"\b(?:mid|early|late)-?\s?\d{4}\b|\bH[12]\s+\d{4}\b|\b(?:end|beginning|start) of \d{4}\b",
    ]), False),
    "missing leading zero": (r"(?<![\w.])\.\d", False),
    "missing comma": (rf"(?<![\d.,-])\b\d{{5,}}\b|(?<![\d.,-])\b(?!19\d\d|20\d\d)\d{{4}}\b(?![-/])|\b(?:19|20)\d\d\s+(?:{COUNT_NOUNS})\b", False),
    "number format": (r"\b\d[\d,.]*\s*percent\b|\b\d+(?:\.\d+)?x\b|[$€£]\d[\d,.]*[kKmMbB]\b", True),
    "prediction (review)": (r"\bwould\b|\bwill (?:\w+ )?(?:cut|raise|reduce|increase|save|cost|improve|grow|fall|drop|rise|shrink|slow|speed|lose|gain|hurt|help|delay|reach|hit|exceed|double|halve)", True),
    "small-rate decimals (review)": (r"\b0\.\d{2,}%", False),
    "rounding (review)": (r"(?<![\d.])\d+%(?=[^.]*\bfrom\s+[$€£]?\d)", False),
    "rounding": (r"\b[1-9]\d*\.\d{2,}%|\b\d+\.\d{2,}\s+times\b", False),
    "abbreviated term": (r"\b(?:YoY|QoQ|MoM|ETA|ECD|EOD|EOW|EOQ|EOY|w/o|w/|wk|wks|mo|mos|yr|yrs)\b", False),
    "unclear unit": (r"(?<!percentage )(?<!basis )[+-]?\b\d+(?:\.\d+)?\s*(?:points?|pts?)\b", True),
    "passive voice": (r"\b(?:is|are|was|were|been|being|be|get|gets|got|gotten|getting)\s+(?:\w+ly\s+)?(?:(?!(?:red|need|feed|shed|bed|understaffed|overstaffed|interested|concerned|pleased|excited|located|based|aligned|prepared|satisfied|worried|committed|dedicated|focused|involved|qualified|experienced|skilled|talented|surprised|disappointed|tired|bored|confused|organized|motivated|engaged|equipped|staffed|funded)\b)\w+ed|(?!open\b|often\b|even\b|seven\b|eleven\b)\w+en|built|lost|sold|made|paid|sent|held|kept|left|set|cut|put|run|done|found|told|led|met|spent|bought|caught|brought|thought)\b(?!\s+than)", True),
    "more than (review)": (r"\bmore than\s+[$€£]?\d", True),
    "stock opener or closer": (r"(?:^|[.?!]\s+)(?:In conclusion|In summary|To summarize|To sum up|Overall|Ultimately|At the end of the day|Needless to say|It goes without saying)\b", True),
    "sentence starts with a numeral": (r"^\d", False),
    "spelled-out number (review)": (r"\b(?:two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|twenty|thirty|forty|fifty|hundred|thousand)\b(?!-)", True),
    "relative date (review)": (r"\bin (?:a|one|two|three|four|five|six|\d+) (?:days?|weeks?|months?)\b|\bwithin (?:a|\d+) (?:days?|weeks?|months?)\b", True),
}
PCT_CHANGE = r"\d+(?:\.\d+)?%[^.]*?\bfrom\s+\d+(?:\.\d+)?%\s+to\s+\d+(?:\.\d+)?%"

def day(y, m, d): return (datetime.date(y, m, d) - today).days
def precision(s):
    out = []
    def tk_after(token):
        i = s.find(token)
        return i >= 0 and "TK" in " ".join(s[i:].split()[:6])  # matches TK and TKNUM
    for d, mo, y in re.findall(OK_DAY, s):
        try: n = day(int(y), MONTHS.index(mo) + 1, int(d))
        except ValueError:
            out.append(f"{d}-{mo}-{y} is not a real date"); continue
        if n > 90: out.append(f"(review) {d}-{mo}-{y} is {n} days away: keep the day only if the date is certain")
    for mo, y in re.findall(OK_MONTH, s):
        m, y = MONTHS.index(mo) + 1, int(y)
        start, end = day(y, m, 1), day(y, m, calendar.monthrange(y, m)[1])
        if end < 0: continue                                           # past month
        if tk_after(f"{mo}-{y}"): continue                             # D3: a TK tag asks for the finer date
        if start <= 0: out.append(f"(review) {mo}-{y} includes today: fine for a past event or a monthly figure, otherwise give the exact day"); continue
        if end < 91: out.append(f"(review) {mo}-{y} is within 90 days: fine for a monthly figure; for a date, give the exact day or add a TK tag (D3)")
        elif start > 180: out.append(f"{mo}-{y} is more than 180 days away: use the quarter")
        elif start <= 90 < end or start <= 180 < end:
            out.append(f"(review) {mo}-{y} straddles the {90 if start <= 90 < end else 180}-day line: check which side the estimated day falls on (D6)")
    for q, y in re.findall(OK_QTR, s):
        q, y = int(q), int(y)
        end = day(y, 3 * q, calendar.monthrange(y, 3 * q)[1])
        if end < 0: continue                                           # past quarter
        if tk_after(f"Q{q} {y}"): continue                              # D3
        if day(y, 3 * q - 2, 1) <= 0:
            out.append(f"(review) Q{q} {y} includes today: fine for a past event; for a date or a forecast period, give the month or day, or add a TK tag (N6, D3)"); continue
        if end <= 180: out.append(f"Q{q} {y} ends within 180 days: use the month or exact day, or keep it and add a TK tag (D3)")
    return out

found = {k: [] for k in ["long sentence", "malformed TK tag", *checks, "size word without a measure", "size word far from its measure (review)", "bare % for change between percentages", "change without its size", "date precision"]}
found["malformed TK tag"] = malformed
found["fragment label (review)"] = [f"bold lead-in {b!r}" for b in bold_frag]
for s in sentences:
    n = len(s.split())
    if n >= 25:
        found["long sentence"].append(f"{n} words: {s[:110]}")
    m = mask(s)
    for name, (pat, ci) in checks.items():
        if name == "fragment label (review)" and s in heading_texts: continue
        target = name
        if name == "rounding" and len(re.findall(r"\d+\.\d{2,}%", m)) >= 2:
            target = "small-rate decimals (review)"           # N4 allows 2 decimals when rounding hides a difference
        for hit in re.finditer(pat, m, flags=re.I if ci else 0):
            found[target].append(f"{hit.group(0).strip()!r} in: {s[:110]}")
    clean = re.sub(FIXED, " ", m, flags=re.I)
    has_measure = re.search(MEASURE, clean, flags=re.I)
    for hit in re.finditer(SIZE, clean, flags=re.I):
        near = " ".join(clean[:hit.start()].split()[-4:] + clean[hit.end():].split()[:4])
        if has_measure and not re.search(MEASURE, near, flags=re.I):
            found["size word far from its measure (review)"].append(f"{hit.group(0)!r} in: {s[:110]}")
        if not has_measure:
            found["size word without a measure"].append(f"{hit.group(0)!r} in: {s[:110]}")
    if re.search(PCT_CHANGE, m) and not re.search(r"percentage points?|basis points?|relative", m, flags=re.I):
        found["bare % for change between percentages"].append(s[:110])
    if re.search(r"\bfrom\s+\d[\d,.]*%\s*(?:in \w+\s+)?to\s+\d[\d,.]*%", m) and not re.search(r"percentage points?|basis points?|relative|\d[\d,.]*%[^%]*\bfrom\b", m):
        found["change without its size"].append(s[:110])
    found["date precision"] += precision(s)

nps = []
single_source = any(re.search(r"\b(?:come|comes) from\b", b, flags=re.I) for b in blocks[:3])
for bi, b in enumerate(blocks):
    if bi in headings: continue
    mb = mask(b)
    if re.search(r"\d", re.sub(r"\bTK(?:NUM)?\b", "", mb)):
        if not re.search(r"DATE|calendar year|fiscal year|FY\d{4}|in the \d+ (?:days|weeks) to", mb, flags=re.I):
            nps.append(f"no period in paragraph: {b[:90]}")
        if not single_source and not re.search(r"\bTK(?:NUM)?\b|according to|comes from|reported by|\bquote\b|\b(?:system|dashboard|tracker|survey|log) shows\b|reports?\b|\bfrom (?:the|our) [\w -]+(?:system|dashboard|tool|team|survey|tracker|log|data)\b|\bthe [\w -]+(?:system|dashboard|tracker|team) (?:shows|found|reports|forecasts|estimates|projects)", b, flags=re.I):
            nps.append(f"no source in paragraph: {b[:90]}")
found["figure without period or source (review)"] = nps
# N7: after one source is named for the whole piece, flag later mentions of it
repeat_src = []
if single_source:
    m0 = next((re.search(r"\b(?:come|comes) from (?:our |the )?([\w -]{3,40}?)(?:\s+(?:as of|in|for|on)\b|[,.\"]|$)", b, flags=re.I) for b in blocks[:3] if re.search(r"\b(?:come|comes) from\b", b, flags=re.I)), None)
    full = m0.group(1).strip() if m0 else None
    noun = full.split()[-1].lower() if full else None
    src_pat = r"\baccording to\b|\bthe source\b|\bthe (?:data|figures|report|numbers)\b|" + (r"\b" + re.escape(full) + r"\b|" if full else "") + r"\bour (?:notes|records|page|itinerary|tracker|data|log|spreadsheet|sheet)\b" + (r"|\bthe (?:[\w-]+ )?" + re.escape(noun) + r"\b" if noun else "")
    for bi, b in enumerate(blocks):
        if bi in headings: continue
        b = re.sub(r"[^.?!]*\b(?:come|comes) from\b[^.?!]*[.?!]?", " ", b, flags=re.I)  # drop the naming sentence
        for hit in re.finditer(src_pat, b, flags=re.I):
            repeat_src.append(f"{hit.group(0)!r} in: {b[max(0, hit.start() - 30):hit.end() + 40]}")
found["single source cited again (review)"] = repeat_src
# structural tics: a heading the next paragraph's first sentence restates, emoji, heavy bold
restated = []
for i in sorted(headings):
    if i + 1 < len(blocks) and (i + 1) not in headings:
        hw = set(re.findall(r"[a-z]{4,}", blocks[i].lower()))
        first = re.split(r"(?<=[.?!])\s", blocks[i + 1])[0]
        fw = set(re.findall(r"[a-z]{4,}", first.lower()))
        if len(hw) >= 3 and len(hw & fw) / len(hw) >= 0.7:
            restated.append(f"heading restated: {blocks[i][:60]} / {first[:60]}")
found["heading restated by first sentence (review)"] = restated
found["emoji"] = re.findall(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]", raw_for_bold)
nbold = len(re.findall(r"\*\*[^*]+\*\*", raw_for_bold))
found["heavy bold (review)"] = [f"{nbold} bold passages"] if nbold > 6 else []
found["list item without end punctuation (review)"] = [f"{u[:100]}" for u in unpunct]
seen, ac_hits = set(), []
SKIP_AC = {"MBR", "P0", "TK", "TKNUM", "DATE", "QUOTE", "IDNUM", "LINK", "FY", "OK", "I", "A", "YoY", "QoQ", "MoM"}
body = " ".join(sentences)
for mt in re.finditer(r"\b[A-Z0-9]*[A-Z][A-Z0-9&]{1,5}s?\b", body):
    ac = mt.group(0).rstrip("s") if mt.group(0).endswith("s") and mt.group(0)[:-1].isupper() else mt.group(0)
    if ac in seen or ac in SKIP_AC or re.fullmatch(r"Q[1-4]|H[12]|[A-Z]\d+|FY\d+", ac): continue
    seen.add(ac)
    if not re.search(r"\(\s*" + re.escape(ac) + r"s?\s*\)", body[max(0, mt.start() - 1):mt.end() + 2]):
        ac_hits.append(f"{ac} first appears without its spelled-out form: {body[max(0, mt.start() - 40):mt.end() + 30]}")
if re.search(r"\bFY\d{4}\b", body) and not re.search(r"fiscal year \d{4} \(FY\d{4}\)", body, flags=re.I):
    ac_hits.append("FY first appears without \"fiscal year NNNN (FYNNNN)\"")
found["acronym not spelled out (review)"] = ac_hits

CELL_CHECKS = ["latin", "vague", "wrong date format", "missing leading zero", "missing comma", "number format", "rounding", "unclear unit", "abbreviated term"]
for c in cells:
    m = mask(c)
    for name in CELL_CHECKS:
        pat, ci = checks[name]
        for hit in re.finditer(pat, m, flags=re.I if ci else 0):
            found[name].append(f"{hit.group(0).strip()!r} in table cell: {c[:80]}")
    found["date precision"] += precision(c)

total = 0
for name, hits in found.items():
    total += 0 if "(review)" in name else len([h for h in hits if not str(h).startswith("(review)")])
    print(f"{name}: {len(hits)}")
    for h in hits:
        print("   ", h)
print(f"\nRule breaks: {total}. The script covers only part of the rules; read the draft against the checklist too.")
