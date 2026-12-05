---
name: apple-design
description: Designregeln für einen cleanen, hochwertigen Look im Apple-Stil – Layout, Farben, hell/dunkel, Hover-/Klick-/Fokus-Animationen. Gilt für jede Oberfläche (v. a. Case 1), Diagramme UND das Pitch Deck. Nutzen bei jeder Arbeit an Oberfläche, Folien oder Diagrammen.
---

# Design im Apple-Look

Ziel: Es soll aussehen wie ein fertiges Produkt, nicht wie ein Hackathon-Prototyp. **Weniger ist mehr.**

## Grundregeln
1. **Weißraum:** großzügige Abstände nach 8-px-Raster (8/16/24/32/48). Lieber ein Element weniger.
2. **Eine Aussage pro Bildschirm/Folie:** große Überschrift, kurzer Untertitel, ein Hauptelement.
3. **Typografie:** Systemschrift, fette, eng gesetzte Überschriften, ruhiger Fließtext (max. ~72 Zeichen pro Zeile).
4. **Farben:** Grautöne + **genau eine** Akzentfarbe für Buttons, Auswahl und Kernzahlen.
5. **Formen:** Radius 12–18 px (Karten), Pill-Buttons, weiche Schatten. **Nie Rand + Schatten + Outline gleichzeitig.**
6. **Zahlen groß:** Kernergebnis als große Zahl, kleine Beschriftung darunter, `tabular-nums`.
7. **Keine Emojis** in Überschriften, Buttons oder Tabs. Kein Clipart, keine Farbverläufe als Deko.
8. **Ein primärer Button pro Ansicht.** Alles andere sekundär.

## Bewegung & Zustände (Kurzfassung)
- Hover/Klick 150–250 ms, Einblenden 300–450 ms, Kurve `cubic-bezier(0.25,0.1,0.25,1)`.
- Nur `opacity` und `transform` animieren, nie Breite/Höhe/Ränder. Kein `transition: all`.
- Klick: leicht eindrücken (`scale(0.97)`). Karten-Hover: 2 px anheben + etwas mehr Schatten.
- Auswahl: zarter Akzent-Hintergrund (10–16 %) + Akzent-Text. **Keine** dicken Rahmen.
- Fokus: weicher Ring (`0 0 0 4px` Akzent mit ~35 % Deckkraft), nur bei Tastatur (`:focus-visible`).
- Hover-Effekte **nur** auf Elementen, die klickbar sind.
→ Alle Details und fertige CSS-Werte: [interaktion.md](interaktion.md)

## Standard-Features (beim Bauen der Oberfläche gleich mit einplanen)
- **Hell/Dunkel:** Farben für beide Modi aus den Tokens unten, keine festen Farben verstreut im Code – zentral an einer Stelle definieren.
- **Zustände:** Laden (Spinner/Status mit konkretem Text), Leer (freundlicher Hinweis statt leerer Fläche), Fehler (verständlicher Satz, nie Traceback), Erfolg (kurze Bestätigung).
- **Sprache:** Event ist deutsch – alle sichtbaren Texte in einer Sprache, keine Mischung. DE/EN-Umschalter nur, wenn Zeit übrig ist.
- **Mobil/schmal:** Layout muss auch in schmalem Fenster funktionieren.

## Häufige KI-Designfehler
Vor jeder UI-Abgabe gegen [ki-fehler.md](ki-fehler.md) prüfen.

## Design-Tokens
Standard-Akzent ist Blau. Steht im Briefing eine Hauptfarbe des Partners, wird **nur** der Akzent ersetzt (Oberfläche und Deck), alles andere bleibt.

| Token | Hell | Dunkel |
|---|---|---|
| Hintergrund | `#FFFFFF` | `#111113` |
| Fläche | `#F5F5F7` | `#1C1C1E` |
| Text | `#1D1D1F` | `#F5F5F7` |
| Text sekundär | `#6E6E73` | `#A1A1A6` |
| Linie | `#E5E5EA` | `#2C2C2E` |
| Akzent | `#0071E3` | `#0A84FF` |
| Erfolg / Warnung / Fehler | `#34C759` / `#FF9F0A` / `#FF3B30` | `#30D158` / `#FFD60A` / `#FF453A` |

Schrift: `-apple-system, "SF Pro Text", "Inter", "Segoe UI", sans-serif`

## Umsetzung
- Oberfläche wird am Tag gebaut. Design-Werte (Farben, Radius, Schatten, Animationen) **an einer zentralen Stelle** definieren (z. B. eine Style-Datei), nicht in jeder Seite neu.
- Bei Streamlit: Theme in `.streamlit/config.toml` mit `[theme.light]` und `[theme.dark]`, eigenes CSS nur in einer Style-Datei.
- Kennzahlen als große Zahl mit kleiner Beschriftung (Karte mit weichem Schatten).
- Diagramme: Akzent + Grautöne, keine Gitterlinien, keine Legende, wenn nicht nötig, transparenter Hintergrund (Dunkelmodus!).
- Case 2 hat kein Frontend: dort gelten die Regeln für Diagramme und das Deck.

## Checkliste vor dem Pitch
- [ ] Hell **und** dunkel einmal durchgeklickt (falls Oberfläche vorhanden)
- [ ] Keine gemischten Sprachen in der Oberfläche
- [ ] Nirgends mehr als eine Akzentfarbe, nirgends Emojis in der UI
- [ ] Jede Ansicht hat eine klare Hauptaussage und genau einen primären Button
- [ ] App und Deck sehen aus wie aus einem Guss
