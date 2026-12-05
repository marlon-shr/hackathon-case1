"""Alle sichtbaren Texte der Oberfläche auf Deutsch und Englisch – einzige Stelle dafür.

Sprache kommt aus dem Umschalter oben rechts (an den URL-Parameter ?lang= gebunden,
überlebt also auch ein Neuladen der Seite). Inhalte aus Bundles und policy.yaml bleiben,
wie sie sind: das sind Daten, keine Oberflächentexte.
"""
from __future__ import annotations

import streamlit as st

LANGS = ("DE", "EN")
LANG_KEY = "lang"

T: dict[str, tuple[str, str]] = {
    # Fehler und allgemeine Hinweise
    "load_failed": ("Die Bundles konnten nicht geladen werden.", "The bundles could not be loaded."),
    "call_failed": ("Das hat nicht geklappt. Bitte noch einmal versuchen.", "That didn't work. Please try again."),
    "no_personas": ("Keine Personas gefunden. Bitte solution/policy.yaml prüfen.",
                    "No personas found. Please check solution/policy.yaml."),
    "registry_hints": ("Hinweise aus der Registry: ", "Notes from the registry: "),
    "unknown": ("unbekannt", "unknown"),
    "no_team": ("ohne Team", "no team"),
    "session_started": ("Neue Sitzung für {name} gestartet.", "New session started for {name}."),
    # Umschalter
    "theme_label": ("Darstellung", "Appearance"),
    "light": ("Hell", "Light"),
    "dark": ("Dunkel", "Dark"),
    "lang_label": ("Sprache", "Language"),
    "settings": ("Einstellungen", "Settings"),
    # Navigation
    "nav_home": ("Start", "Home"),
    "nav_sources": ("Quellen", "Sources"),
    "nav_proposal": ("Angebot", "Proposal"),
    "nav_access": ("Zugriffe", "Access"),
    # Startseite nach der Anmeldung + Chat
    "hello": ("Hallo {name}.", "Hello {name}."),
    "hello_sub": ("Frag OpenBrain etwas zu Kunden, Leistungen und Referenzen. Die Antwort kommt nur aus "
                  "deinen verbundenen Bundles, mit Quellen.",
                  "Ask OpenBrain about accounts, offerings and references. Answers come only from your "
                  "connected bundles, with sources."),
    "ask_ph": ("Frag OpenBrain …", "Ask OpenBrain …"),
    "ask_need_bundle": ("Verbinde zuerst mindestens ein Bundle, dann kann OpenBrain antworten.",
                        "Connect at least one bundle first, then OpenBrain can answer."),
    "ask_no_opencode": ("OpenCode ist auf diesem Rechner nicht installiert, der Chat ist deshalb aus.",
                        "OpenCode is not installed on this machine, so the chat is off."),
    "chip_1": ("Was sind unsere USPs für die Ferrostahl-Ausschreibung?",
               "What are our USPs for the Ferrostahl RfP?"),
    "chip_2": ("Wer verantwortet 3C.RISEPath?", "Who owns 3C.RISEPath?"),
    "chip_3": ("Welche Referenzen passen zu einer HANA-Migration?",
               "Which references fit a HANA migration?"),
    "connected_now": ("Verbunden:", "Connected:"),
    "none_connected": ("Noch keine Bundles verbunden.", "No bundles connected yet."),
    "change_sources": ("Quellen ändern", "Change sources"),
    "tile_sources": ("Quellen", "Sources"),
    "tile_sources_l": ("von {total} Bundles verbunden", "of {total} bundles connected"),
    "tile_proposal": ("Angebot", "Proposal"),
    "tile_proposal_l": ("von 4 Ergebnissen fertig", "of 4 results ready"),
    "tile_access": ("Zugriffe", "Access"),
    "tile_access_l": ("erlaubt · {d} verweigert", "allowed · {d} denied"),
    "tile_open": ("Öffnen", "Open"),
    "thinking": ("OpenBrain denkt nach", "OpenBrain is thinking"),
    "steps_title": ("So bin ich vorgegangen · {n} Schritte · {s} s", "How I got there · {n} steps · {s} s"),
    "new_chat": ("Neuer Chat", "New chat"),
    "chat_cost": ("Jede Frage startet OpenCode mit {model} und kostet Guthaben.",
                  "Every question starts OpenCode with {model} and uses credit."),
    "chat_error": ("OpenBrain konnte nicht antworten.", "OpenBrain could not answer."),
    "chat_sources": ("Quellen", "Sources"),
    "stop": ("Stopp", "Stop"),
    "step_search": ("Sucht nach", "Searching for"),
    "step_open_concept": ("Liest", "Reading"),
    "step_follow_links": ("Folgt Links von", "Following links from"),
    "step_list_concepts": ("Blättert in", "Browsing"),
    "step_suggest_bundles": ("Sucht passende Bundles zu", "Finding bundles for"),
    "step_list_bundles": ("Prüft die verbundenen Bundles", "Checking connected bundles"),
    "step_denied": ("verweigert", "denied"),
    "step_skill": ("Lädt den Skill", "Loading skill"),
    "step_connect_bundle": ("Verbindet", "Connecting"),
    "step_disconnect_bundle": ("Trennt", "Disconnecting"),
    "access_hint": ("Jede Suche und jedes Öffnen – von dir oder deinem Agenten – mit Entscheidung und Grund.",
                    "Every search and every open – by you or your agent – with decision and reason."),
    "tab_text": ("Text einfügen", "Paste text"),
    "tab_file": ("Datei hochladen", "Upload file"),
    "manual_start": ("Manuell in OpenCode starten", "Start manually in OpenCode"),
    "more_options": ("Weitere Optionen", "More options"),
    "bundles_title": ("Bundles", "Bundles"),
    "group_meta": ("{n} von {total} verbunden", "{n} of {total} connected"),
    "card_meta_short": ("{n} Konzepte · {acc}", "{n} concepts · {acc}"),
    "card_tip": ("{team} · Stand {date}", "{team} · updated {date}"),
    "check_summary": ("Prüfung · {ok} OK · {warn} Hinweise · {fail} Fehler",
                      "Check · {ok} OK · {warn} notes · {fail} errors"),
    # Startseite
    "hero_title": ("Vom Ausschreibungstext zum belegten Angebot.", "From tender text to an evidenced proposal."),
    "hero_text": ("OpenBrain verbindet deinen Agenten mit dem Wissen von 3C: Kunden, Leistungen, Referenzen und "
                  "Preismodelle. Jede Aussage hat eine Quelle, und jeder sieht nur, was er sehen darf.",
                  "OpenBrain connects your agent to 3C's knowledge: accounts, offerings, references and pricing "
                  "models. Every statement has a source, and everyone sees only what they are allowed to see."),
    "step1_t": ("Quellen verbinden", "Connect sources"),
    "step1_p": ("Thema eingeben, passende Bundles werden vorgeschlagen. Ein Klick verbindet sie mit dem Agenten.",
                "Enter a topic and matching bundles are suggested. One click connects them to the agent."),
    "step2_t": ("Ausschreibung geben", "Provide the tender"),
    "step2_p": ("Text einfügen oder Datei hochladen. Der Agent zieht die Anforderungen heraus.",
                "Paste text or upload a file. The agent extracts the requirements."),
    "step3_t": ("Belegtes Angebot", "Evidenced proposal"),
    "step3_p": ("Präsentation, Bid Note, Quellenkarte und Denkschritte, automatisch geprüft.",
                "Presentation, bid note, source map and reasoning steps, checked automatically."),
    "who_are_you": ("Wer bist du?", "Who are you?"),
    "login": ("Anmelden", "Sign in"),
    # Kopfzeile
    "signed_in_as": ("Angemeldet als", "Signed in as"),
    "pick_persona": ("Persona wählen", "Choose persona"),
    # Quellen
    "sources": ("Quellen", "Sources"),
    "topic": ("Thema", "Topic"),
    "topic_ph": ("Worum geht es? z. B. ein Thema aus der Ausschreibung",
                 "What is it about? e.g. a topic from the tender"),
    "searching": ("Suche passende Bundles …", "Looking for matching bundles …"),
    "no_match": ("In den für dich sichtbaren Bundles passt nichts dazu. Versuch andere oder englische Begriffe.",
                 "Nothing matches in the bundles you can see. Try other terms."),
    "connect_all": ("Alle {n} Vorschläge verbinden", "Connect all {n} suggestions"),
    "connect_one": ("Vorschlag verbinden", "Connect suggestion"),
    "hits_meta": ("{n} passende Inhalte · z. B. {ex}", "{n} matching items · e.g. {ex}"),
    "connected": ("verbunden", "connected"),
    "connect": ("Verbinden", "Connect"),
    "hits_title": ("Treffer in verbundenen Bundles", "Results in connected bundles"),
    "open_by_id": ("Konzept per ID öffnen", "Open concept by ID"),
    "id_ph": ("bundle:pfad, z. B. aus einer Antwort des Agenten", "bundle:path, e.g. from an agent answer"),
    "open": ("Öffnen", "Open"),
    "count": ("<b>{n}</b> von {total} Bundles mit deinem Agenten verbunden",
              "<b>{n}</b> of {total} bundles connected to your agent"),
    "kind_account": ("Kunden", "Accounts"),
    "kind_portfolio": ("Portfolios", "Portfolios"),
    "all_visible": ("alles sichtbar", "fully visible"),
    "no_access": ("kein Zugriff", "no access"),
    "partly_visible": ("{n} sichtbar · nur {lv}", "{n} visible · {lv} only"),
    "no_desc": ("Keine Beschreibung hinterlegt.", "No description available."),
    "team_unknown": ("Team unbekannt", "Team unknown"),
    "card_meta": ("{n} Konzepte · Stand {date} · {acc}", "{n} concepts · updated {date} · {acc}"),
    # Tokenvorhersage (ui/tokens.py)
    "fc_title": ("Tokenvorhersage", "Token forecast"),
    "fc_none": ("Noch keine Messwerte – nach dem ersten Lauf steht hier eine Vorhersage.",
                "No measurements yet – a forecast appears here after the first run."),
    "fc_pick": ("Wähle Bundles, dann steht hier, was ein Lauf damit braucht.",
                "Pick bundles to see what a run will need."),
    "fc_offer": ("Angebot", "Proposal"),
    "fc_question": ("Frage", "Question"),
    "fc_line": ("≈ <b>{tok}</b> Tokens · {lo}–{hi} · ≈ {usd}{dur}", "≈ <b>{tok}</b> tokens · {lo}–{hi} · ≈ {usd}{dur}"),
    "fc_dur": (" · ≈ {m} min", " · ≈ {m} min"),
    "fc_basis": ("{n} Bundles · {kn} Tokens sichtbares Wissen für deine Persona",
                 "{n} bundles · {kn} tokens of knowledge visible to your persona"),
    "fc_help": ("Schätzung aus {n} gemessenen Läufen (OpenCode-Datenbank, Kosten laut OpenRouter). Verarbeitete "
                "Tokens = Eingabe + Ausgabe + Cache; der Großteil ist günstiges Cache-Lesen. Jeder neue Lauf "
                "wird nachgemessen und verbessert die Vorhersage.",
                "Estimate from {n} measured runs (OpenCode database, cost from OpenRouter). Processed tokens = "
                "input + output + cache; most of it is cheap cache reads. Every new run is measured and "
                "improves the forecast."),
    "fc_other_model": (" Gemessen mit anderem Modell als dem aktuellen.", " Measured with a different model than the current one."),
    "fc_table": ("Wie viel brauchen wie viele Bundles?", "How much do how many bundles need?"),
    "fc_col_n": ("Bundles", "Bundles"),
    "fc_table_note": ("Mit der durchschnittlichen sichtbaren Größe deiner Bundles gerechnet; die Zeile deiner "
                      "aktuellen Auswahl ist hervorgehoben.",
                      "Based on the average visible size of your bundles; the row of your current selection "
                      "is highlighted."),
    "fc_card": ("+≈ {tok} Tokens je Angebot", "+≈ {tok} tokens per proposal"),
    "fc_measured": ("Gemessen: {tok} Tokens · {usd} (Vorhersage: {pred})", "Measured: {tok} tokens · {usd} (forecast: {pred})"),
    # Konzept-Ansicht
    "read_concept": ("Konzept lesen", "Read concept"),
    "back": ("Zurück", "Back"),
    "links_out": ("Verweist auf", "Links to"),
    "links_in": ("Wird verlinkt von", "Linked from"),
    # Eingabe
    "input_title": ("Ausschreibung oder Situation", "Tender or situation"),
    "tab_questions": ("Fragen", "Questions"),
    "tab_offer": ("Angebot", "Offer"),
    "chat_unavailable": ("Der Chat ist gerade nicht verfügbar: {err}", "The chat is currently unavailable: {err}"),
    "what_can_i_see": ("Was darf ich sehen?", "What may I see?"),
    "wait_for_answer": ("Erst die laufende Antwort abwarten oder abbrechen.", "Wait for or cancel the running answer first."),
    "need_bundle": ("Verbinde links mindestens ein Bundle. Dein Agent nutzt nur, was hier verbunden ist.",
                    "Connect at least one bundle on the left. Your agent only uses what is connected here."),
    "file_label": ("Datei (.md oder .txt)", "File (.md or .txt)"),
    "text_label": ("Oder Text einfügen", "Or paste text"),
    "text_ph": ("Situation, Frage oder Ausschreibungstext", "Situation, question or tender text"),
    "provide": ("Für den Agenten bereitstellen", "Provide to the agent"),
    "save_failed": ("Die Eingabe konnte nicht gespeichert werden: {err}", "The input could not be saved: {err}"),
    "prompt": ("Nutze den Skill bundles-kombinieren. Eingabe: {file}. Erstelle das vollständige Angebot "
               "(A, B, C, D) und lege die Dateien im Ordner {out}/ ab.",
               "Use the skill bundles-kombinieren. Input: {file}. Create the complete proposal (A, B, C, D) "
               "and write the files to the folder {out}/."),
    "start_agent": ("Agent starten", "Start agent"),
    "start_help": ("Startet OpenCode mit {model}. Jeder Lauf kostet Guthaben.",
                   "Starts OpenCode with {model}. Every run uses credit."),
    "agent_started": ("Agent gestartet.", "Agent started."),
    "model_caption": ("Modell: {model} · jeder Lauf kostet Guthaben", "Model: {model} · every run uses credit"),
    "paste_yourself": ("Oder selbst in OpenCode einfügen:", "Or paste it into OpenCode yourself:"),
    "input_footer": ("OpenCode läuft im Repo-Ordner. Der Agent sieht nur die verbundenen Bundles und nur, was "
                     "deine Persona darf. Änderungen hier gelten sofort.",
                     "OpenCode runs in the repo folder. The agent sees only the connected bundles and only what "
                     "your persona may see. Changes here apply immediately."),
    "running": ("Der Agent arbeitet … {t} min", "The agent is working … {t} min"),
    "cancel": ("Abbrechen", "Cancel"),
    "done": ("Fertig nach {t} min. Ergebnisse im Studio.", "Done after {t} min. Results in the studio."),
    "ended": ("Der Agent wurde beendet (Code {code}). Details im Verlauf.",
              "The agent stopped (code {code}). Details in the log."),
    "agent_log": ("Verlauf des Agenten", "Agent log"),
    "no_output": ("Noch keine Ausgabe.", "No output yet."),
    "upload_hint": ("Markdown oder Text, eine Datei", "Markdown or text, one file"),
    "upload_btn": ("Datei wählen", "Choose file"),
    # Studio
    "studio": ("Studio", "Studio"),
    "art_A": ("Angebotspräsentation", "Proposal presentation"),
    "art_A_h": ("für den Kunden", "for the customer"),
    "art_B": ("Interne Bid Note", "Internal bid note"),
    "art_B_h": ("nur intern", "internal only"),
    "art_C": ("Quellenkarte", "Source map"),
    "art_C_h": ("Aussage → Beleg", "statement → evidence"),
    "art_D": ("Denkschritte", "Reasoning steps"),
    "art_D_h": ("Weg zur Antwort", "path to the answer"),
    "result": ("Ergebnis", "Result"),
    "file_missing": ("Diese Datei gibt es noch nicht.", "This file does not exist yet."),
    "created_at": ("erstellt {t}", "created {t}"),
    "still_open": ("noch offen", "pending"),
    "download": ("Herunterladen", "Download"),
    "no_results": ("Noch keine Ergebnisse für diese Persona. Ausschreibung bereitstellen und den Agenten starten.",
                   "No results for this persona yet. Provide a tender and start the agent."),
    "check": ("Prüfung", "Check"),
    "flag_ok": ("OK", "OK"),
    "flag_warn": ("Hinweis", "Note"),
    "flag_fail": ("Fehler", "Error"),
    "access_title": ("Zugriffe in dieser Sitzung", "Access in this session"),
    "used_bundles": ("Bundles genutzt", "bundles used"),
    "allowed": ("erlaubt", "allowed"),
    "denied": ("verweigert", "denied"),
    "access_log": ("Zugriffsprotokoll", "Access log"),
    "only_denied": ("Nur Verweigerungen", "Denials only"),
    "col_time": ("Zeit", "Time"),
    "col_action": ("Aktion", "Action"),
    "col_concept": ("Konzept", "Concept"),
    "col_decision": ("Entscheidung", "Decision"),
    "col_reason": ("Grund", "Reason"),
    "export_log": ("Protokoll exportieren (JSON)", "Export log (JSON)"),
    "no_access_yet": ("Noch keine Zugriffe. Jede Suche und jedes Öffnen – von dir oder deinem Agenten – erscheint "
                      "hier mit Entscheidung und Grund.",
                      "No access yet. Every search and every open – by you or your agent – appears here with "
                      "decision and reason."),
    "session": ("Sitzung {sid}", "Session {sid}"),
}


def lang() -> str:
    """Aktuelle Sprache: Umschalter, sonst URL-Parameter, sonst Deutsch."""
    value = st.session_state.get(LANG_KEY) or st.query_params.get(LANG_KEY) or "DE"
    return value if value in LANGS else "DE"


def t(key: str, **fmt) -> str:
    """Text in der aktuellen Sprache; fehlt ein Schlüssel, steht der Schlüssel selbst da (fällt beim Testen auf)."""
    de, en = T.get(key, (key, key))
    text = en if lang() == "EN" else de
    return text.format(**fmt) if fmt else text
