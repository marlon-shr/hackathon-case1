---
name: git-sync
description: Eigenen Branch sauber mit main zusammenführen, Konflikte lösen, prüfen, dass main danach noch läuft, und Sicherungspunkte setzen. Enthält Rollback, falls main kaputt ist. Nutzen alle 60–90 Minuten, wenn der Teampartner etwas gepusht hat, oder wenn main nicht mehr startet.
disable-model-invocation: true
---

# Git-Sync

## Ablauf
1. `git status` – ungespeicherte Änderungen? Dann committen (kurze deutsche Nachricht).
2. `git fetch` und `git pull` auf `main`.
3. Eigenen Branch in `main` mergen.
4. **Konflikte:** Beide Versionen erklären (2 Sätze) und eine Lösung vorschlagen, die beide Features behält. Bei Unsicherheit nachfragen, nie einfach eine Seite verwerfen.
5. Prüfen: Läuft die Lösung mit dem Startbefehl aus der README („Starten“) ohne Fehler? Neue Pakete → vorher installieren (`pip install -r requirements.txt`).
6. Erst dann `git push`.
7. Sicherungspunkt setzen: nächste freie Nummer mit `git tag -l "demo-*"` ermitteln, dann `git tag demo-N && git push origin demo-N`.
8. Zurück auf den eigenen Branch und `main` hineinmergen, damit er aktuell ist.

## Rollback
Wenn `main` nach einem Merge nicht mehr läuft:
1. Kaputten Commit finden: `git log --oneline -10`
2. Rückgängig machen, ohne die Historie umzuschreiben:
   - normaler Commit: `git revert <hash>`
   - Merge-Commit: `git revert -m 1 <hash>`
3. Prüfen, dass die Lösung mit dem Startbefehl aus der README wieder läuft, dann `git push`.
4. Den Teampartner informieren – der Fix kommt danach neu über den eigenen Branch.

**Notfall kurz vor dem Pitch:** `git checkout demo-N` (letzter guter Sicherungspunkt) und die Demo von dort zeigen. Ändert nichts am Repo; danach mit `git checkout main` zurück.

Nie `git reset --hard` mit anschließendem `git push --force` auf `main` – das zerstört die Branches des Partners.

## Regeln
- `main` ist immer demo-fähig. Nichts pushen, was nicht läuft.
- Niemals `git push --force` auf `main`.
- `.env`, `.claude/settings.local.json` und `data/private/` niemals committen.
- Branch-Namen: `<vorname>/<thema>`, z. B. `marlon/profiler`.

## Häufige Befehle
```bash
git checkout -b marlon/profiler        # neuen Branch anlegen
git add . && git commit -m "Profiler"  # speichern
git checkout main && git pull          # main aktualisieren
git merge marlon/profiler              # eigenen Stand einbauen
git push                               # hochladen
git checkout marlon/profiler && git merge main   # Branch wieder aktuell machen
git tag demo-3 && git push origin demo-3         # Sicherungspunkt
git revert -m 1 <hash>                 # kaputten Merge rückgängig machen
git checkout demo-3                    # Notfall: letzten guten Stand zeigen
```
