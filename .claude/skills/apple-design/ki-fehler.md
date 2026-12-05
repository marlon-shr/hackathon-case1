# Typische Designfehler von KI-generierten Oberflächen

Vor jeder UI-Abgabe durchgehen. Gefundene Fehler direkt beheben.

## Farbe & Deko
- [ ] Lila-blaue Farbverläufe, Neon, „Glassmorphism“ überall → einfarbige Flächen, eine Akzentfarbe
- [ ] Jede Kategorie in einer anderen Farbe → Grautöne, Akzent nur für das Wichtigste
- [ ] Emojis in Überschriften, Buttons, Tabs, Metriken → entfernen
- [ ] Text auf Farbverlauf oder Bild ohne ausreichenden Kontrast → einfarbiger Hintergrund
- [ ] Graue Schrift zu hell (Kontrast < 4,5 : 1) → `#6E6E73` hell / `#A1A1A6` dunkel als Minimum

## Ränder & Flächen
- [ ] Doppelte Rahmen: Container mit Rand in Container mit Rand → nur äußerste Ebene abgrenzen
- [ ] Rand **und** Schatten **und** Hintergrundfarbe gleichzeitig → eines davon reicht
- [ ] Alles in Karten gepackt → Karten nur für zusammengehörige, gleichrangige Blöcke
- [ ] Unterschiedliche Radien wild gemischt → 12–18 px Karten, Pill für Buttons, sonst 10–12 px
- [ ] Harte schwarze Schatten (`rgba(0,0,0,.3)`) → sehr weich, Deckkraft 4–9 %
- [ ] Browser-Fokusrand (blau/orange, eckig) sichtbar oder komplett entfernt → weicher `:focus-visible`-Ring

## Layout & Text
- [ ] Alles zentriert, auch Fließtext und Tabellen → Text linksbündig, nur Titel/Hero zentriert
- [ ] Endlose Textzeilen über volle Breite → max. ~72 Zeichen
- [ ] Zufällige Abstände (13 px, 22 px …) → 8-px-Raster
- [ ] Zahlen in Tabellen linksbündig / springend → rechtsbündig, `tabular-nums`
- [ ] Mehrere primäre Buttons nebeneinander → einer primär, Rest sekundär
- [ ] Gemischte Sprachen („Upload starten“, „Submit“) → alle Texte in einer Sprache
- [ ] Englische Title Case im Deutschen („Neue Analyse Starten“) → normale deutsche Schreibung
- [ ] Platzhalter: „Lorem ipsum“, „John Doe“, „Test 123“, „Projektname“ → echte Beispielinhalte

## Bewegung
- [ ] `transition: all` → nur die Eigenschaften, die sich ändern
- [ ] Animationen > 500 ms oder hüpfend → 150–250 ms, ruhige Kurve
- [ ] Hover-Effekt auf nicht klickbaren Elementen → entfernen
- [ ] Hover verändert Größe/Rand und verschiebt Layout → nur `transform`/`box-shadow`/Farbe
- [ ] Alles gleichzeitig animiert beim Laden → nur Hauptinhalt sanft einblenden

## Dunkelmodus
- [ ] Feste Farben im Code (`#FFFFFF`, `black`) → Farben zentral an einer Stelle definieren
- [ ] Reines Schwarz + reines Weiß → `#111113` / `#F5F5F7`
- [ ] Schatten als einzige Abgrenzung → im Dunkeln feine helle Innenkante
- [ ] Diagramme mit weißem Hintergrund → transparenter Hintergrund, Farben aus den Tokens
- [ ] Gleicher Akzent wie im Hellen wirkt zu dunkel → `#0A84FF`

## Zustände
- [ ] Kein Ladehinweis, App wirkt eingefroren → Spinner/Status mit Text
- [ ] Leere Seite, bevor etwas hochgeladen ist → kurzer Hinweis, was zu tun ist
- [ ] Traceback oder englische Fehlermeldung sichtbar → verständlicher Satz, Details klein darunter
- [ ] Keine Rückmeldung nach Aktion → `st.toast`
