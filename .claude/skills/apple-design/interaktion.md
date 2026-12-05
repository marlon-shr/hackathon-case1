# Interaktion & Animation – Details

Konkrete Werte für Oberflächen-Elemente. Beim Bauen der Oberfläche als Vorgabe nutzen.

## Timing
| Was | Dauer | Kurve |
|---|---|---|
| Hover (Farbe, Schatten) | 180 ms | `cubic-bezier(0.25,0.1,0.25,1)` |
| Klick (eindrücken) | 120 ms | gleiche Kurve |
| Element erscheint | 300–450 ms | ease-out (schnell starten, sanft enden) |
| Element verschwindet | 150–200 ms | ease-in (kürzer als Erscheinen) |
| Liste nacheinander einblenden | 30–50 ms Versatz pro Eintrag, max. 8 Einträge | |

Nie über 500 ms für UI-Reaktionen. Kein Federn/Hüpfen (`bounce`, `elastic`), kein Drehen, kein Blinken.

## Zustände pro Element
| Element | Ruhe | Hover | Klick | Fokus (Tastatur) | Ausgewählt |
|---|---|---|---|---|---|
| Primär-Button | Akzent, weißer Text | Akzent etwas heller | `scale(0.97)` | Ring 4 px | – |
| Sekundär-Button | Fläche, Text | Akzent-Tönung + Akzent-Text | `scale(0.97)` | Ring 4 px | – |
| Karte (klickbar) | Schatten leicht | `translateY(-2px)` + Schatten stärker | `scale(0.99)` | Ring 4 px | Akzent-Tönung + 1,5 px Akzent-Kante innen (`inset box-shadow`) |
| Karte (nicht klickbar) | Schatten leicht | **keine Änderung** | – | – | – |
| Eingabefeld | gefüllt (Fläche), kein Rand | – | – | Ring 4 px | – |
| Tab / Segment | Text sekundär | Text Akzent | – | Ring | Text primär + Unterstrich/Pill |
| Listenzeile | transparent | Fläche | – | Ring | Akzent-Tönung |
| Upload-Feld | gestrichelt, Linienfarbe | Kante Akzent + Tönung | – | Ring | – |

## Saubere Ränder – so geht's
- Ränder als `box-shadow` (innen: `inset 0 0 0 1px`) statt `border` → keine Layout-Verschiebung bei Hover.
- Fokus-Ring per `box-shadow`, **nicht** `outline` (der wird je nach Browser eckig/orange).
- Browser-Standard-Outline nur entfernen, wenn ein eigener `:focus-visible`-Ring da ist.
- Verschachtelte Rundungen: innerer Radius = äußerer Radius − Innenabstand (sonst wirken Ecken „dick“).
- `overflow: hidden` auf Containern mit Radius, damit Inhalte (Tabellen, Bilder) die Ecken nicht überdecken.
- Im Dunkelmodus keine Schatten (unsichtbar), sondern feine helle Innenkante (`rgba(255,255,255,0.06)`).

## Bewegung respektieren
Immer `@media (prefers-reduced-motion: reduce)` → Animationen aus.

## Ladeanimationen
- < 1 s: nichts zeigen.
- 1–10 s: `st.spinner` mit konkretem Text („Analysiere 3 Dokumente …“).
- > 10 s oder mehrere Schritte: `st.status` mit Schritten, die abgehakt werden – wirkt in der Demo professionell.
- Skeleton statt Spinner, wenn Layout schon bekannt ist (graue Platzhalterflächen mit sanftem Pulsieren 1,5 s).
