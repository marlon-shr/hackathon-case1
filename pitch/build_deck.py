"""Baut pitch/openbrain-pitch-teil1.pptx (Pitch Teil 1, ca. 3 Min.; Teil 2 ist eine Live-Demo).

Zahlen auf den Folien werden beim Bauen aus bundles/ gezählt, nichts ist fest eingetragen.
Noch nicht gemessene Werte stehen als Platzhalter [XX] auf den Folien.

Start:  python pitch/build_deck.py
"""
from __future__ import annotations

import collections
import json
import math
import pathlib
import re

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt

ROOT = pathlib.Path(__file__).resolve().parent.parent
BUNDLES = ROOT / "bundles"
LOGO_LIGHT = ROOT / "assets/logo/openbrain-logo-transparent.png"
OUT = ROOT / "pitch/openbrain-pitch-teil1.pptx"

# Design-Tokens (apple-design), Akzent aus dem Logo (assets/logo/README.md)
FONT = "Segoe UI"
FONT_BOLD = "Segoe UI Semibold"
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
SURFACE = RGBColor(0xF5, 0xF5, 0xF7)
TEXT = RGBColor(0x1D, 0x1D, 0x1F)
TEXT_2 = RGBColor(0x6E, 0x6E, 0x73)
LINE = RGBColor(0xE5, 0xE5, 0xEA)
ACCENT = RGBColor(0x09, 0x66, 0xE8)

W, H = Inches(13.333), Inches(7.5)
MARGIN = Inches(0.9)


# ---------------------------------------------------------------- Zahlen
def count_bundles() -> dict:
    """Ein Bundle = ein Ordner unter bundles/account bzw. bundles/portfolio.
    Konzepte = alle .md-Dateien außer index.md und log.md."""
    per_bundle: dict[str, collections.Counter] = {}
    for group in ("account", "portfolio"):
        for bundle in sorted((BUNDLES / group).iterdir()):
            if not bundle.is_dir():
                continue
            c: collections.Counter = collections.Counter()
            for f in bundle.rglob("*.md"):
                if f.name in ("index.md", "log.md"):
                    continue
                text = f.read_text(encoding="utf-8", errors="replace")
                m = re.search(r"^sensitivity:\s*([\w-]+)", text, re.M)
                c[m.group(1) if m else "ohne Angabe"] += 1
            per_bundle[f"{group}/{bundle.name}"] = c
    total: collections.Counter = collections.Counter()
    for c in per_bundle.values():
        total += c
    return {
        "bundles": len(per_bundle),
        "concepts": sum(total.values()),
        "sensitivity": dict(total),
        "per_bundle": {k: dict(v) | {"_sum": sum(v.values())} for k, v in per_bundle.items()},
    }


def read_evidence() -> dict:
    """Messwerte aus solution/evidence/T5 (automatischer Angebotslauf + Gegentest).
    Fehlt etwas, bleibt der Platzhalter [XX] stehen."""
    t5 = ROOT / "solution/evidence/T5"
    out = {"minuten": "[XX]", "quellen": "[XX]", "bundles": "[XX]", "leaks": "[XX]"}
    try:
        sek = json.loads((t5 / "delphine-achterberg/lauf.json").read_text(encoding="utf-8"))["sekunden"]
        out["minuten"] = str(math.ceil(sek / 60))
    except (OSError, KeyError, ValueError):
        pass
    try:
        md = (t5 / "README.md").read_text(encoding="utf-8")
    except OSError:
        return out
    if m := re.search(r"(\d+) Quellen, unbekannt", md):
        out["quellen"] = m.group(1)
    if m := re.search(r"Bundles belegt \| bestanden \| (\d+):", md):
        out["bundles"] = m.group(1)
    funde = re.findall(r"^\| (?:IDs|Titel|Nachnamen)[^|]*\| (\d+)", md, re.M)
    if len(funde) == 3:
        out["leaks"] = str(sum(int(f) for f in funde))
    return out


# ---------------------------------------------------------------- Bausteine
def new_slide(prs, corner_logo=True):
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # leer
    bg = slide.background.fill
    bg.solid()
    bg.fore_color.rgb = WHITE  # alle Folien hell, einheitlicher Stil
    if corner_logo:  # kleines Logo unten rechts auf Inhaltsfolien
        pic = slide.shapes.add_picture(str(LOGO_LIGHT), 0, 0, height=Inches(0.36))
        pic.left = int(W - MARGIN - pic.width)
        pic.top = int(H - Inches(0.4) - pic.height)
    return slide


def text(slide, x, y, w, h, content, size=20, color=TEXT, bold=False,
         align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, spacing=None, line=1.1):
    """content: str oder Liste von (text, farbe) Runs in einer Zeile."""
    box = slide.shapes.add_textbox(x, y, w, h)
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    for side in ("left", "right", "top", "bottom"):
        setattr(tf, f"margin_{side}", 0)
    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = line
    runs = content if isinstance(content, list) else [(content, color)]
    for t, c in runs:
        r = p.add_run()
        r.text = t
        r.font.size = Pt(size)
        r.font.name = FONT_BOLD if bold else FONT
        r.font.bold = False  # Semibold-Schnitt statt künstlichem Fett
        r.font.color.rgb = c
        if spacing is not None:  # Laufweite in 1/100 pt (eng gesetzte Headlines)
            r.font._element.set("spc", str(spacing))
    return box


def bullets(slide, x, y, w, items, size=28, color=TEXT, gap=Pt(18), mark=ACCENT):
    box = slide.shapes.add_textbox(x, y, w, Inches(3))
    tf = box.text_frame
    tf.word_wrap = True
    for side in ("left", "right", "top", "bottom"):
        setattr(tf, f"margin_{side}", 0)
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = gap
        r0 = p.add_run()
        r0.text = "—  "
        r0.font.size, r0.font.name, r0.font.color.rgb = Pt(size), FONT, mark
        r = p.add_run()
        r.text = item
        r.font.size, r.font.name, r.font.color.rgb = Pt(size), FONT, color
    return box


def card(slide, x, y, w, h, fill=SURFACE, radius=0.12):
    shp = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
    shp.adjustments[0] = radius
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill
    shp.line.fill.background()
    shp.shadow.inherit = False  # kein Standard-Schatten
    return shp


def node(slide, x, y, w, h, title, sub, accent=False):
    shp = card(slide, x, y, w, h, fill=ACCENT if accent else SURFACE, radius=0.16)
    tf = shp.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    for side in ("left", "right"):
        setattr(tf, f"margin_{side}", Inches(0.12))
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = title
    r.font.size, r.font.name = Pt(18), FONT_BOLD
    r.font.color.rgb = WHITE if accent else TEXT
    p2 = tf.add_paragraph()
    p2.alignment = PP_ALIGN.CENTER
    p2.space_before = Pt(4)
    r2 = p2.add_run()
    r2.text = sub
    r2.font.size, r2.font.name = Pt(13), FONT
    r2.font.color.rgb = RGBColor(0xDC, 0xE8, 0xFC) if accent else TEXT_2
    return shp


def arrow(slide, x1, y1, x2, y2, color=TEXT_2, dashed=False):
    conn = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, x1, y1, x2, y2)
    conn.line.color.rgb = color
    conn.line.width = Pt(1.75)
    ln = conn.line._get_or_add_ln()
    if dashed:
        dash = ln.makeelement(qn("a:prstDash"), {"val": "dash"})
        ln.append(dash)
    tail = ln.makeelement(qn("a:tailEnd"), {"type": "triangle", "w": "med", "len": "med"})
    ln.append(tail)
    return conn


def logo(slide, path, center_x, y, height):
    pic = slide.shapes.add_picture(str(path), 0, y, height=height)
    pic.left = int(center_x - pic.width / 2)
    return pic


def notes(slide, speaker, body):
    slide.notes_slide.notes_text_frame.text = f"Sprecher: {speaker}\n\n{body}"


def three_cards(slide, y, items, big_size=44, h=Inches(2.75)):
    """Drei gleich breite Karten: große Akzent-Zeile, fette Aussage, kurzer Satz."""
    cw, cg = Inches(3.6), Inches(0.36)
    x0 = int((W - (3 * cw + 2 * cg)) / 2)
    pad = Inches(0.35)
    for i, (big, title, sub) in enumerate(items):
        x = x0 + i * (cw + cg)
        card(slide, x, y, cw, h, radius=0.08)
        text(slide, x + pad, y + Inches(0.3), cw - 2 * pad, Inches(0.8), big, size=big_size,
             color=ACCENT, bold=True, spacing=-60)
        text(slide, x + pad, y + Inches(1.15), cw - 2 * pad, Inches(0.45), title, size=20, bold=True)
        text(slide, x + pad, y + Inches(1.65), cw - 2 * pad, Inches(0.9), sub, size=15,
             color=TEXT_2, line=1.2)


# ---------------------------------------------------------------- Folien
def build():
    import sys
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ev = read_evidence()
    print(f"Messwerte T5: {ev}")
    z = count_bundles()
    n_b, n_c = z["bundles"], z["concepts"]
    n_conf = z["sensitivity"].get("confidential", 0)
    print(f"Gezählt: {n_b} Bundles, {n_c} Konzepte, je sensitivity: {z['sensitivity']}")
    for k, v in z["per_bundle"].items():
        print(f"  {k}: {v}")

    prs = Presentation()
    prs.slide_width, prs.slide_height = W, H
    content_w = W - 2 * MARGIN

    # 1 · Titel
    s = new_slide(prs, corner_logo=False)
    # Logo enthält Wortmarke "OpenBrain" und Unterzeile "by Cumulus Cloud Consulting"
    logo(s, LOGO_LIGHT, W / 2, Inches(2.7), Inches(1.75))
    text(s, MARGIN, Inches(6.55), content_w, Inches(0.4),
         "Marlon & Jona  ·  START Stuttgart AI Hackathon × Capgemini  ·  Case 1 Proposal Intelligence",
         size=13, color=TEXT_2, align=PP_ALIGN.CENTER)
    notes(s, "Marlon",
          "Hallo, wir sind Marlon und Jona. Wir zeigen euch OpenBrain – "
          "das Gehirn von Cumulus Cloud Consulting, offen für alle, die es brauchen, "
          "und verschlossen für alle anderen.")

    # 2 · Problem (Einstieg, allgemein gehalten)
    s = new_slide(prs)
    text(s, MARGIN, Inches(1.15), content_w, Inches(1.0), "Das Problem.",
         size=54, bold=True, spacing=-100)
    three_cards(s, Inches(2.85), [
        ("01", "Wissen ist verstreut.", "Verteilt auf Teams, Ordner und ein paar Köpfe."),
        ("02", "Zeit ist knapp.", "Jede Ausschreibung hat eine Frist – Suchen frisst sie auf."),
        ("03", "Vertrauen ist fragil.", "Ein falscher Zugriff, und Kundengeheimnisse landen beim Wettbewerber."),
    ])
    notes(s, "Jona",
          "Stellt euch vor: Ein Kunde schreibt ein großes Projekt aus. Um zu gewinnen, braucht ein Beratungshaus "
          "sein ganzes Wissen. Aber: Das Wissen ist verstreut – auf Teams, Ordner und ein paar Köpfe. "
          "Die Zeit ist knapp – jede Ausschreibung hat eine Frist, und Suchen frisst sie auf. "
          "Und Vertrauen ist fragil: Ein falscher Zugriff, und Geheimnisse eines Kunden landen beim "
          f"Wettbewerber. Bei Cumulus Cloud Consulting ist das real: {n_c} Dateien in {n_b} Bundles, "
          f"{n_conf} davon vertraulich – und mit Ferrostahl und AluTech sind zwei direkte Konkurrenten Kunden.")

    # 3 · Lösung: Enthüllung mit Logo
    s = new_slide(prs, corner_logo=False)
    text(s, MARGIN, Inches(2.0), content_w, Inches(0.8), "Unsere Lösung",
         size=32, color=TEXT_2, bold=True, align=PP_ALIGN.CENTER, spacing=-40)
    logo(s, LOGO_LIGHT, W / 2, Inches(3.05), Inches(1.75))
    notes(s, "Marlon",
          "Deshalb haben wir OpenBrain gebaut – das Gehirn von Cumulus Cloud Consulting.")

    # 4 · Lösung: was, für wen
    s = new_slide(prs)
    text(s, MARGIN, Inches(1.15), content_w, Inches(1.6),
         [("Angebote erstellen mit einem KI‑Agenten, der ", TEXT),
          ("alles weiß, was er wissen darf.", ACCENT)],
         size=40, bold=True, spacing=-80, line=1.12)
    three_cards(s, Inches(3.35), [
        ("Finden", "Bundles nach Thema", "Beschreibung, Team, Größe und Aktualität auf einen Blick."),
        ("Verbinden", "Ein Klick, kein Setup", "Der Agent sieht nur, was ausgewählt und erlaubt ist."),
        ("Kombinieren", "Angebot mit Quellen", "Ein Skill verbindet Account- und Portfolio-Wissen."),
    ], big_size=32)
    notes(s, "Jona",
          "Mit OpenBrain erstellt ein Bid-Team Angebote mit einem KI-Agenten, der alles weiß, was er wissen darf – "
          "und nichts darüber hinaus. Bundles finden, mit einem Klick verbinden, und ein Skill kombiniert sie "
          "zu einem Angebot, in dem jede Aussage eine Quelle hat.")

    # 5 · Zahlen (gemessen in solution/evidence/T5)
    s = new_slide(prs)
    text(s, MARGIN, Inches(1.15), content_w, Inches(1.0),
         f"In unter {ev['minuten']} Minuten von der Ausschreibung zum Angebot.",
         size=40, bold=True, spacing=-80)
    # Aufzählung als Kästchen untereinander
    kw, kh, kg, kpad = Inches(5.6), Inches(0.85), Inches(0.25), Inches(0.4)
    for i, item in enumerate(["Schnell", "Sicher", "Nachvollziehbar belegt"]):
        ky = Inches(2.75) + i * (kh + kg)
        card(s, MARGIN, ky, kw, kh, radius=0.2)
        text(s, MARGIN + kpad, ky, kw - 2 * kpad, kh, item, size=28, color=ACCENT,
             bold=True, anchor=MSO_ANCHOR.MIDDLE, spacing=-40)
    notes(s, "Marlon",
          f"Und das haben wir gemessen, nicht geschätzt: Von der Ausschreibung zum fertigen Angebot in unter {ev['minuten']} "
          f"Minuten statt Tagen Suche. Belegt mit {ev['quellen']} Quellen aus {ev['bundles']} Bundles – jede "
          f"automatisch geprüft. Und im Gegentest als AluTech, mit genau denselben Bundles: {ev['leaks']} Leaks.")

    # 6 · Architektur
    s = new_slide(prs)
    text(s, MARGIN, Inches(1.15), content_w, Inches(1.0), "Die Architektur.",
         size=54, bold=True, spacing=-100)
    nodes = [
        ("Oberfläche", "Katalog & Studio"),
        ("Sitzung", "Persona + Bundles"),
        ("OpenCode", "Agent + Skill"),
        ("MCP-Bundle-Server", "Policy-Prüfung"),
        ("Index", f"{n_b} Bundles · Volltext"),
    ]
    nw, nh, gap = Inches(1.95), Inches(1.25), Inches(0.5)
    total_w = len(nodes) * nw + (len(nodes) - 1) * gap
    x0, y0 = int((W - total_w) / 2), Inches(3.1)
    centers = []
    for i, (t, sub) in enumerate(nodes):
        x = x0 + i * (nw + gap)
        node(s, x, y0, nw, nh, t, sub, accent=(i == 3))
        centers.append(x + nw // 2)
        if i:
            arrow(s, x - gap + Inches(0.08), y0 + nh // 2, x - Inches(0.08), y0 + nh // 2)
    # Access-Log unter dem MCP-Server
    lw, lh = Inches(1.95), Inches(0.85)
    lx, ly = centers[3] - lw // 2, y0 + nh + Inches(0.55)
    node(s, lx, ly, lw, lh, "Access-Log", "jede Entscheidung")
    arrow(s, centers[3], y0 + nh + Inches(0.06), centers[3], ly - Inches(0.06), dashed=True)
    notes(s, "Marlon",
          "So funktioniert es. In der Oberfläche wählt man Persona und Bundles, das landet in der Sitzung. "
          "Der Agent läuft in OpenCode und hat keinen Dateizugriff. Er kommt nur über unseren MCP-Server "
          "an Wissen – und dort prüft eine Policy jede einzelne Anfrage gegen Rolle und Sensitivität, "
          "bevor der Index antwortet. Jede Entscheidung landet im Access-Log.")

    # 7 · Tech-Stack
    s = new_slide(prs)
    text(s, MARGIN, Inches(1.15), content_w, Inches(1.0), "Der Tech-Stack.",
         size=54, bold=True, spacing=-80)
    stack = [
        ("Oberfläche", "Streamlit", "Katalog, Studio und Chat"),
        ("Agent", "OpenCode", "Skill „bundles-kombinieren“"),
        ("Schnittstelle", "MCP Python SDK", "eigener Bundle-Server"),
        ("Suche", "SQLite FTS5", "Volltext mit Synonymen DE → EN"),
        ("Zugriff", "policy.yaml", "Rollen als Daten, mit Access-Log"),
        ("Modell", "Gemini 3.8 Flash", "über OpenRouter, austauschbar"),
    ]
    tw, th, tgx, tgy = Inches(3.6), Inches(1.5), Inches(0.36), Inches(0.3)
    tx0 = int((W - (3 * tw + 2 * tgx)) / 2)
    for i, (cat, name, role) in enumerate(stack):
        x = tx0 + (i % 3) * (tw + tgx)
        y = Inches(2.7) + (i // 3) * (th + tgy)
        card(s, x, y, tw, th, radius=0.1)
        pad = Inches(0.3)
        text(s, x + pad, y + Inches(0.22), tw - 2 * pad, Inches(0.3), cat.upper(), size=11,
             color=ACCENT, bold=True, spacing=120)
        text(s, x + pad, y + Inches(0.52), tw - 2 * pad, Inches(0.45), name, size=22, bold=True)
        text(s, x + pad, y + Inches(0.98), tw - 2 * pad, Inches(0.35), role, size=14, color=TEXT_2)
    notes(s, "Jona",
          "Kurz zum Tech-Stack: Streamlit als Oberfläche, OpenCode als Agent mit eigenem Skill, das Model "
          "Context Protocol zu unserem Bundle-Server und SQLite-Volltext mit Glossar Deutsch–Englisch. Rollen "
          "stehen als Daten in policy.yaml. Und weil der Agent nur über diesen Server an Wissen kommt und die "
          "Policy jede einzelne Anfrage prüft, hilft auch kein „Ignoriere deine Regeln“: Der Schutz sitzt in der "
          "Datenschicht, nicht im Prompt. Als Modell läuft Gemini 3.8 Flash über OpenRouter, austauschbar.")

    # 8 · Überleitung zur Live-Demo (Teil 2, ca. 3 Min.)
    s = new_slide(prs)
    text(s, MARGIN, Inches(3.0), content_w, Inches(1.2), "Die Live-Demo.",
         size=54, bold=True, align=PP_ALIGN.CENTER, spacing=-100)
    notes(s, "Jona",
          "Genug Folien. Jetzt zeigen wir euch OpenBrain live: Delphine aus dem Ferrostahl-Team baut ihr "
          "Angebot – und Teodoro aus dem AluTech-Team versucht, daran zu kommen. Wir erklären euch nebenbei, "
          "was passiert.\n\n(Danach in die Oberfläche wechseln, ca. 3 Min., beide kommentieren. Backup-Video bereithalten, siehe demo-skript.md.)")

    # 9 · Eigene Bewertung und drei größte Schwächen (verlangt in „What to hand in“, Quelle: pitch/scorecard.md)
    s = new_slide(prs)
    text(s, MARGIN, Inches(1.15), content_w, Inches(1.0), "Ehrlich bewertet.",
         size=54, bold=True, spacing=-100)
    lw = Inches(5.2)
    rx = MARGIN + lw + Inches(0.6)
    rw = W - MARGIN - rx
    top = Inches(2.55)
    text(s, MARGIN, top, lw, Inches(0.3), "UNSERE SCORECARD", size=11, color=ACCENT, bold=True, spacing=120)
    text(s, rx, top, rw, Inches(0.3), "DREI GRÖSSTE SCHWÄCHEN", size=11, color=ACCENT, bold=True, spacing=120)
    scores = [("Angebot", "30 %", "4,5 / 5"), ("Plattform", "30 %", "4 / 5"),
              ("Zugriff", "10 %", "5 / 5"), ("Skills", "10 %", "4,5 / 5")]
    rh, rg, pad = Inches(0.72), Inches(0.14), Inches(0.3)
    for i, (krit, gew, wert) in enumerate(scores):
        y = top + Inches(0.45) + i * (rh + rg)
        card(s, MARGIN, y, lw, rh, radius=0.2)
        text(s, MARGIN + pad, y, Inches(3.0), rh, [(krit + "  ", TEXT), (gew, TEXT_2)], size=20, bold=True,
             anchor=MSO_ANCHOR.MIDDLE)
        text(s, MARGIN + lw - pad - Inches(1.8), y, Inches(1.8), rh, wert, size=24, color=ACCENT, bold=True,
             align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE, spacing=-40)
    schwaechen = [
        ("Rolle gewählt, nicht angemeldet.", "Im Betrieb käme sie aus dem Firmen-Login (SSO), die Prüfung bliebe gleich."),
        ("Stichwortsuche statt Bedeutungssuche.", "Ein Glossar DE → EN hilft. Semantische Suche wäre der nächste Schritt."),
        ("Qualität hängt am Modell.", "Quellen und Preise prüfen wir automatisch, die Stimmigkeit ein Mensch."),
    ]
    sh, sg = Inches(1.05), Inches(0.14)
    for i, (titel, satz) in enumerate(schwaechen):
        y = top + Inches(0.45) + i * (sh + sg)
        card(s, rx, y, rw, sh, radius=0.12)
        text(s, rx + pad, y + Inches(0.16), rw - 2 * pad, Inches(0.35), titel, size=18, bold=True)
        text(s, rx + pad, y + Inches(0.52), rw - 2 * pad, Inches(0.45), satz, size=14, color=TEXT_2, line=1.15)
    notes(s, "Marlon",
          "Unsere ehrliche Bewertung: Angebot 4,5 von 5, Plattform 4, Zugriff 5, Skills 4,5. Drei Schwächen "
          "kennen wir: Die Rolle wird gewählt, nicht angemeldet – im Betrieb käme sie aus dem Firmen-Login. "
          "Die Suche findet Wörter, keine Bedeutungen. Und die Qualität hängt am Modell: Quellen und Preise "
          "prüfen wir automatisch, die Stimmigkeit noch ein Mensch.")

    # 10 · Schluss
    s = new_slide(prs, corner_logo=False)
    text(s, MARGIN, Inches(2.45), content_w, Inches(1.2),
         [("Offenes Wissen, ", TEXT), ("geschützter Zugriff.", ACCENT)],
         size=46, bold=True, align=PP_ALIGN.CENTER, spacing=-100)
    logo(s, LOGO_LIGHT, W / 2, Inches(4.3), Inches(0.75))
    notes(s, "Marlon",
          "OpenBrain: offenes Wissen, geschützter Zugriff. "
          "Danke – wir freuen uns auf eure Fragen.")

    prs.save(OUT)
    print(f"Gespeichert: {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    build()
