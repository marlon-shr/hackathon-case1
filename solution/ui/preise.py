"""Preisprüfung der Ergebnisse A/B gegen die dokumentierten 3C-Spannen – ohne KI, deterministisch.

Nichts ist im Code fest: Tagessatz-Spannen und Freigabestufen werden zur Laufzeit aus den
Portfolio-Bundles gelesen, die die Persona sehen darf (z. B. eine Tabelle „Rate Bands“ mit
„EUR 300–450/day“ und Sätze wie „Commercial Board up to EUR 25m“). Ändert sich das Bundle,
ändert sich die Prüfung mit. Fehlen die Spannen, wird das gemeldet statt still übersprungen.
"""
from __future__ import annotations

import re

NUM = r"\d[\d.,]*"
DASH = r"\s*[–—-]\s*"
# Spanne in den Bundles: "EUR 300–450/day" (Tabellenzeile oder Fließtext)
BAND_RE = re.compile(rf"EUR\s*({NUM}){DASH}({NUM})\s*/\s*day", re.I)
# Freigabestufen: "Deal Desk lead up to EUR 5m" / "Executive Committee above EUR 25m"
TIER_RE = re.compile(rf"([A-Z][A-Za-z&]*(?: [A-Za-z&]+){{0,3}}?) (up to|above) EUR\s*({NUM})\s*(m|k|bn)?\b")
REVIEW_RE = re.compile(rf"review\w*[^.\n]*?above EUR\s*({NUM})\s*(m|k|bn)?\b", re.I)

# Beträge im Ergebnis (deutsch und englisch)
CUR = r"(?:EUR|€)"
DAY_UNIT = r"(?:/\s*(?:day|tag|pt|personentag)|pro\s+(?:tag|personentag|pt)|per\s+(?:day|person-day)|je\s+(?:tag|pt))"
DAY_RE = [
    re.compile(rf"{CUR}\s*({NUM})\s*{DAY_UNIT}", re.I),                   # EUR 1,100/day · € 950 pro Tag
    re.compile(rf"({NUM})\s*{CUR}\s*{DAY_UNIT}", re.I),                   # 1.100 €/Tag · 950 EUR pro PT
    re.compile(rf"tagess[aä]tz\w*\D{{0,25}}?({NUM})\s*{CUR}", re.I),      # Tagessatz von 1.100 €
    re.compile(rf"tagess[aä]tz\w*\D{{0,25}}?{CUR}\s*({NUM})", re.I),      # Tagessatz: EUR 1.100
]
BIG = r"(m|mio\.?|million(?:en)?|mrd\.?|bn|k|tsd\.?)"
TOTAL_RE = [
    re.compile(rf"{CUR}\s*({NUM})\s*{BIG}(?![a-z])", re.I),               # EUR 12m · € 12,5 Mio.
    re.compile(rf"({NUM})\s*{BIG}\s*{CUR}", re.I),                        # 12,5 Mio. € · 3 Mio EUR
]
FACTOR = {"m": 1e6, "mio": 1e6, "million": 1e6, "millionen": 1e6, "mrd": 1e9, "bn": 1e9, "k": 1e3, "tsd": 1e3}


def to_number(s: str) -> float | None:
    """'1,100' / '1.100' -> 1100 · '12,5' / '12.5' -> 12.5 · '0.5' -> 0.5"""
    s = s.strip(".,")
    if re.fullmatch(r"\d{1,3}([.,]\d{3})+", s):        # Tausendertrenner
        return float(re.sub(r"[.,]", "", s))
    try:
        return float(s.replace(",", "."))
    except ValueError:
        return None


def _factor(unit: str | None) -> float:
    return FACTOR.get((unit or "").lower().rstrip("."), 1.0)


def _eur(text: str) -> str:
    return f"{text:,.0f}".replace(",", ".") if isinstance(text, float) else str(text)


# ---------------------------------------------------------------- Spannen aus den Bundles

def rules(platform, persona: str | None, can_read) -> dict:
    """{bands: [(label, lo, hi, uid)], tiers: [(name, 'up to'|'above', eur, uid)], review: (eur, uid)|None}"""
    bands, tiers, review = [], [], None
    for b in platform.bundles.values():
        if b.kind != "portfolio":
            continue
        for c in b.concepts.values():
            if "EUR" not in c.body or not can_read(persona, c)[0]:
                continue
            for line in c.body.splitlines():
                for m in BAND_RE.finditer(line):
                    lo, hi = to_number(m.group(1)), to_number(m.group(2))
                    if lo is None or hi is None:
                        continue
                    cells = [x.strip() for x in line.strip().strip("|").split("|")]
                    label = cells[0] if line.lstrip().startswith("|") and len(cells) > 1 else \
                        " ".join(re.findall(r"[A-Za-z]+", line[:m.start()])[-3:]) or "Spanne"
                    bands.append((label, lo, hi, c.uid))
                if "approv" in line.lower():
                    for m in TIER_RE.finditer(line):
                        v = to_number(m.group(3))
                        if v is not None:
                            name = re.sub(r"^(?:Approval tiers?:?\s*)", "", m.group(1)).strip()
                            tiers.append((name, m.group(2), v * _factor(m.group(4)), c.uid))
                if review is None and (m := REVIEW_RE.search(line)):
                    v = to_number(m.group(1))
                    if v is not None:
                        review = (v * _factor(m.group(2)), c.uid)
    tiers.sort(key=lambda t: (t[2], t[1] == "above"))
    return {"bands": bands, "tiers": tiers, "review": review}


def required_tier(value: float, tiers: list) -> tuple | None:
    """Kleinste Stufe 'up to X' mit value <= X, sonst die Stufe 'above'."""
    for t in tiers:
        if t[1] == "up to" and value <= t[2]:
            return t
    above = [t for t in tiers if t[1] == "above" and value > t[2]]
    return above[-1] if above else None


# ---------------------------------------------------------------- Prüfung

def _plain(text: str) -> str:
    text = re.sub(r"<(script|style)\b.*?</\1>", " ", text, flags=re.S | re.I)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", text))


def find_day_rates(text: str) -> list[tuple[float, str]]:
    out, seen = [], set()
    for rx in DAY_RE:
        for m in rx.finditer(text):
            v = to_number(m.group(1))
            if v is not None and 50 <= v <= 20000 and m.start(1) not in seen:   # dieselbe Zahl nur einmal
                seen.add(m.start(1))
                out.append((v, m.group(0).strip()))
    return out


THRESHOLD_RE = re.compile(r"(up to|above|below|over|under|bis|über|ueber|ab|unter|typically|typisch\w*|from)\W*$", re.I)
RANGE_AFTER_RE = re.compile(rf"^\s*[–—-]\s*{CUR}?\s*\d")
RANGE_BEFORE_RE = re.compile(r"\d\s*\S{0,6}\s*[–—-]\s*$")


def _is_price(text: str, start: int, end: int) -> bool:
    """Schwellen („up to EUR 25m“, „ab 1 Mio.“) und Spannen („EUR 0.5m–40m“) sind Regeln, keine Preise."""
    before, after = text[max(0, start - 25):start], text[end:end + 8]
    return not (THRESHOLD_RE.search(before) or RANGE_AFTER_RE.match(after) or RANGE_BEFORE_RE.search(before))


def find_totals(text: str) -> list[tuple[float, str]]:
    out, seen = [], set()
    for rx in TOTAL_RE:
        for m in rx.finditer(text):
            v = to_number(m.group(1))
            if v is not None and m.start(1) not in seen and _is_price(text, m.start(), m.end()):
                seen.add(m.start(1))
                out.append((v * _factor(m.group(2)), m.group(0).strip()))
    return out


# Beträge, die nicht unser Preis sind: Budgets und Investitionen des Kunden, Initiativen, Umsätze.
# Wortstämme, damit auch „Kundenbudget“, „Budgetzahlen“ oder „Initiativen-Bewertung“ passen.
CONTEXT_RE = re.compile(r"budget|capex|investition|invest|initiative|beantragt|umsatz|revenue|turnover|"
                        r"programm|program\b|genehmigt|bewilligt|approved|marge|margin|verlust", re.I)
# Woran man in B einen Angebotspreis erkennt.
OFFER_RE = re.compile(r"angebotspreis|angebotswert|angebotssumme|gesamtpreis|festpreis|vertragswert|auftragswert|"
                      r"\btcv\b|honorar|unser preis|wir bieten|offer(?:ed)? price|contract value|total price|\bfee\b", re.I)


def _segments(text: str) -> list[str]:
    """Zusammenhang eines Betrags: Zeile, Listenpunkt oder Tabellenzeile (A ist HTML, B Markdown)."""
    plain = text
    if "<" in text:
        plain = re.sub(r"<(script|style)\b.*?</\1>", " ", text, flags=re.S | re.I)
        plain = re.sub(r"</(tr|p|li|h\d|div|td)>|<br\s*/?>", "\n", plain, flags=re.I)
        plain = re.sub(r"<[^>]+>", " ", plain)
    # Ganze Zeilen, nicht Sätze: „EUR 4,2 Mio. Budget“ würde sonst nach „Mio.“ getrennt.
    return [line for line in plain.splitlines() if line.strip()]


def offer_totals(text: str, need_offer_word: bool) -> tuple[list[tuple[float, str]], list[str]]:
    """Beträge, die als Vertragswert gelten, und die übergangenen (Budgets, Kontext).
    need_offer_word: In B zählt ein Betrag nur mit Angebotsbezug im selben derselben Zeile."""
    totals, skipped = [], []
    for seg in _segments(text):
        found = find_totals(re.sub(r"\s+", " ", seg))
        if not found:
            continue
        if CONTEXT_RE.search(seg) or (need_offer_word and not OFFER_RE.search(seg)):
            skipped += [s for _, s in found]
        else:
            totals += found
    return totals, skipped


def check(texts: dict[str, str], platform, persona: str | None, can_read) -> tuple[list, dict]:
    """texts: {'A': html, 'B': markdown}. Rückgabe: (findings [(stufe, text)], stats)."""
    findings: list[tuple[str, str]] = []
    stats: dict = {}
    r = rules(platform, persona, can_read)
    plain = {k: _plain(v) for k, v in texts.items() if v}
    rates = [(k, v, s) for k, t in plain.items() for v, s in find_day_rates(t)]
    # Vertragswert: Beträge in A (geht an den Kunden), in B nur mit Angebotsbezug.
    # Budgets und Investitionen des Kunden sind Kontext, nicht unser Preis.
    totals, skipped = [], []
    for k, t in texts.items():
        if t:
            tot, sk = offer_totals(t, need_offer_word=(k != "A"))
            totals += [(k, v, s) for v, s in tot]
            skipped += sk
    stats["Tagessätze"] = len(rates)
    if skipped:
        stats["Beträge ohne Angebotsbezug"] = len(skipped)
    if not rates and not totals and not skipped:
        return findings, stats
    if not r["bands"]:
        findings.append(("warn", "Preise gefunden, aber in den sichtbaren Bundles keine Tagessatz-Spannen "
                                 "(EUR …–…/day). Preise lassen sich nicht prüfen."))
    else:
        lo = min(b[1] for b in r["bands"])
        hi = max(b[2] for b in r["bands"])
        uids = [b[3] for b in r["bands"]]
        src = [max(set(uids), key=uids.count)]   # Konzept mit den meisten Spannen (z. B. die Rate-Band-Tabelle)
        out = [(k, s) for k, v, s in rates if not lo <= v <= hi]
        if out:
            findings.append(("fail", f"Tagessatz außerhalb der 3C-Spannen (EUR {_eur(lo)}–{_eur(hi)}/Tag laut "
                                     f"{src[0]}): " + "; ".join(f"{k}: „{s}“" for k, s in out[:4])
                                     + ". Abweichung braucht eine Freigabe des Deal Desk."))
        elif rates:
            findings.append(("ok", ("Der Tagessatz liegt" if len(rates) == 1 else f"Alle {len(rates)} Tagessätze liegen")
                                   + " in den 3C-Spannen "
                                   f"(EUR {_eur(lo)}–{_eur(hi)}/Tag, {src[0]})."))
    if totals:
        # Der Preis an den Kunden steht in A; B nur, wenn A keinen nennt
        pool = [t for t in totals if t[0] == "A"] or totals
        top_k, top_v, top_s = max(pool, key=lambda t: t[1])
        stats["größter Betrag"] = f"EUR {_eur(top_v)}"
        tier = required_tier(top_v, r["tiers"])
        b_text = plain.get("B", "").lower()
        if tier:
            name = tier[0]
            short = " ".join(name.split()[:2]).lower()   # „Deal Desk lead“ gilt auch als „Deal Desk“
            if name.lower() in b_text or (len(name.split()) > 2 and short in b_text):
                findings.append(("ok", f"Größter Betrag „{top_s}“ ({top_k}) braucht Freigabe durch {name}; "
                                       f"die Bid Note nennt sie."))
            else:
                findings.append(("warn", f"Größter Betrag „{top_s}“ ({top_k}) braucht Freigabe durch {name} "
                                         f"(laut {tier[3]}). Die Bid Note nennt diese Stufe nicht."))
        elif r["tiers"]:
            findings.append(("warn", f"Für „{top_s}“ passt keine dokumentierte Freigabestufe."))
        if r["review"] and top_v > r["review"][0] and "deal desk" not in b_text:
            findings.append(("warn", f"Über EUR {_eur(r['review'][0])} prüft der Deal Desk jedes Angebot "
                                     f"({r['review'][1]}). Die Bid Note erwähnt das nicht."))
    elif skipped:
        examples = ", ".join(f"„{s}“" for s in list(dict.fromkeys(skipped))[:3])
        findings.append(("warn", f"Kein Angebotspreis genannt, die Freigabestufe ist erst prüfbar, wenn der Preis feststeht. "
                                 f"{len(skipped)} Beträge in B sind Budgets oder Kontext des Kunden und zählen nicht als "
                                 f"Vertragswert (z. B. {examples})."))
    return findings, stats
