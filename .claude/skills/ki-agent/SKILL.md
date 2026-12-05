---
name: ki-agent
description: KI-Agenten bauen, die eigene Werkzeuge (Python-Funktionen) nutzen und mehrere Schritte selbst planen – inklusive Multi-Agenten-Workflows, Prüfschritten und nachvollziehbarem Protokoll. Nutzen, wenn die Lösung mehr als eine einzelne Frage-Antwort braucht (Case 2 Harness, Case 3 AutoML, Case 1 Skills).
---

# KI-Agenten bauen

Der Code entsteht am Tag. Dieser Skill legt fest, **wie** wir Agenten bauen.

## Grundmuster
1. **Werkzeuge:** 2–6 normale Python-Funktionen mit klarem Docstring, einfachen Eingaben, kurzer Text-/JSON-Rückgabe. Rechnen, Daten laden, Dateien schreiben, Tests ausführen = Werkzeug, nie dem LLM überlassen.
2. **Schleife:** Das Modell wählt pro Schritt ein Werkzeug (Tool Calling über OpenRouter oder JSON-Antwort `{"werkzeug": …, "argumente": …}`), wir führen aus und geben das Ergebnis zurück. Max. Schrittzahl begrenzen (z. B. 8).
3. **Protokoll:** Jeden Schritt mitschreiben (Gedanke, Werkzeug, Argumente, Ergebnis, Tokens, Dauer) – als Datei (z. B. JSONL) und, falls es eine Oberfläche gibt, sichtbar. Das ist Transparenz und wirkt in der Demo stark.
4. **Sicherheitsnetz:** Werkzeug-Fehler an den Agenten zurückgeben statt abzustürzen. Aktionen mit echter Wirkung nur simulieren oder bestätigen lassen.

## Multi-Agenten (Case 3, ggf. Case 1)
- Rollen klar trennen, z. B. Profiler → Modellwähler/Tuner → Evaluator → Code-Generator → Tester.
- Agenten tauschen **Dateien/strukturierte Ergebnisse** aus, keine langen Chatverläufe (spart Tokens).
- Deterministische Schritte (Datenprofil, Training, Metriken, Tests) als normaler Code; das LLM entscheidet nur, wo Urteil nötig ist.
- Token- und Laufzeit pro Lauf messen und ausgeben (Case 3 bewertet Kosten und Laufzeit).

## Harness-Elemente (Case 2)
- **Regeln** (immer/nie), **Missions-Vorlage** (Ziel, Scope, Abnahmekriterien, offene Fragen), **Wissen** (Definitionen, Entscheidungen, Learnings als Dateien), **Checks** (Ergebnis prüfen, Mehrdeutigkeit/Risiken erkennen und eskalieren), **Übergabe** (Ergebnis, Belege, offene Punkte, verifiziert/nicht verifiziert).
- Kern und Use-Case-Konfiguration strikt trennen: neuer Use Case = neue Konfigurationsdatei, kein neuer Code.
- Fallen (Prompt-Injection in Daten, personenbezogene Daten, Widersprüche) als eigene Checks, Funde in der Übergabe auflisten.

## Wann KEIN Agent?
Wenn ein einzelner KI-Aufruf oder normaler Code reicht. Agenten sind langsamer, teurer und können sich verlaufen.
